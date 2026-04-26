import threading
from rest_framework.decorators import api_view
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from django.shortcuts import get_object_or_404
from openai import OpenAIError
from rest_framework.exceptions import APIException

from .models import AssessmentResult, Lesson, LessonProgress, LessonWord, Question, User
from .openai_service import (
    extract_vocabulary_from_script,
    generate_lesson_script,
    generate_personalized_roadmap,
    generate_audio_for_script,
)
from .serializers import (
    AssessmentResultSerializer,
    CompleteLessonSerializer,
    ExtractVocabularySerializer,
    GenerateLessonScriptSerializer,
    GeneratePersonalizedRoadmapSerializer,
    LessonDetailSerializer,
    LessonProgressSerializer,
    LessonQuestionSerializer,
    LessonSerializer,
    LessonWordSerializer,
    LoginSerializer,
    QuestionSerializer,
    SignupSerializer,
    SubmitAssessmentSerializer,
    SubmitPracticeSerializer,
    UserSerializer,
    get_tokens_for_user,
)


@api_view(['GET'])
def health_check(request):
    return Response({'status': 'ok', 'app': 'users'})


class SignupView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return Response(
            {
                'user': UserSerializer(user).data,
                'tokens': get_tokens_for_user(user),
            },
            status=201,
        )


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(
            data=request.data,
            context={'request': request},
        )
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']

        return Response(
            {
                'user': UserSerializer(user).data,
                'tokens': get_tokens_for_user(user),
            },
        )


class QuestionListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        questions = Question.objects.filter(level=request.user.level).order_by('?')[:10]
        serializer = QuestionSerializer(questions, many=True)
        return Response(serializer.data)


class SubmitAssessmentView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        latest_result = request.user.assessment_results.order_by('-created_at').first()
        if not latest_result:
            return Response({'detail': 'No assessment taken yet.'}, status=404)
        return Response({
            'result': AssessmentResultSerializer(latest_result).data,
            'roadmap_generated': True
        })

    def post(self, request):
        serializer = SubmitAssessmentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        submitted_answers = serializer.validated_data['answers']
        question_ids = [item['question_id'] for item in submitted_answers]
        questions = Question.objects.in_bulk(question_ids)

        correct_count = 0
        weak_areas = []

        for item in submitted_answers:
            question = questions.get(item['question_id'])
            if not question:
                continue

            submitted_answer = item['answer'].strip()
            correct_answer = question.correct_answer.strip()

            if submitted_answer.lower() == correct_answer.lower():
                correct_count += 1
            else:
                weak_areas.append(
                    {
                        'question_id': question.id,
                        'question': question.text,
                        'submitted_answer': submitted_answer,
                        'correct_answer': question.correct_answer,
                    }
                )

        total_questions = len(submitted_answers)
        score = round((correct_count / total_questions) * 100)
        level = get_level_for_score(score)

        result = AssessmentResult.objects.create(
            user=request.user,
            score=score,
            level=level,
            weak_areas=weak_areas,
        )

        request.user.level = level
        request.user.save(update_fields=['level', 'updated_at'])

        def generate_roadmap_task(user_id, lvl, sc, wa):
            from .models import User
            usr = User.objects.get(id=user_id)
            try:
                create_personalized_roadmap(
                    user=usr,
                    level=lvl,
                    score=sc,
                    weak_areas=wa,
                )
            except Exception as e:
                print(f"Error generating roadmap in background: {e}")

        threading.Thread(
            target=generate_roadmap_task,
            args=(request.user.id, level, score, weak_areas)
        ).start()

        return Response(
            {
                'result': AssessmentResultSerializer(result).data,
                'correct_answers': correct_count,
                'total_questions': total_questions,
                'roadmap_generated': True,
                'roadmap_error': None,
            },
            status=201,
        )


def get_level_for_score(score):
    if score <= 40:
        return User.Level.BEGINNER
    if score <= 70:
        return User.Level.INTERMEDIATE
    return User.Level.ADVANCED


class RoadmapView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        personalized_lessons = Lesson.objects.filter(
            user=request.user,
            level=request.user.level,
        ).order_by('day_number')
        lessons = personalized_lessons

        if not personalized_lessons.exists():
            lessons = Lesson.objects.filter(
                user__isnull=True,
                level=request.user.level,
            ).order_by('day_number')

        progress_dict = {
            p.lesson_id: p.completed
            for p in LessonProgress.objects.filter(user=request.user, lesson__in=lessons)
        }

        serializer = LessonSerializer(lessons, many=True, context={'progress_dict': progress_dict})

        is_generating = False
        if not personalized_lessons.exists():
            from .models import AssessmentResult
            if AssessmentResult.objects.filter(user=request.user).exists():
                is_generating = True

        return Response(
            {
                'level': request.user.level,
                'is_personalized': personalized_lessons.exists(),
                'is_generating': is_generating,
                'lessons': serializer.data,
            }
        )


class LessonDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, lesson_id):
        lesson = get_object_or_404(
            Lesson.objects.prefetch_related('words'),
            id=lesson_id,
        )
        serializer = LessonDetailSerializer(lesson)
        return Response(serializer.data)


class PracticeQuestionListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, lesson_id):
        lesson = get_object_or_404(Lesson, id=lesson_id)
        questions = lesson.questions.all()
        serializer = LessonQuestionSerializer(questions, many=True)

        return Response(
            {
                'lesson_id': lesson.id,
                'topic': lesson.topic,
                'questions': serializer.data,
            }
        )


class SubmitPracticeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = SubmitPracticeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        lesson_id = serializer.validated_data['lesson_id']
        submitted_answers = serializer.validated_data['answers']
        lesson = get_object_or_404(Lesson, id=lesson_id)
        question_ids = [item['question_id'] for item in submitted_answers]
        questions = lesson.questions.in_bulk(question_ids)

        correct_count = 0
        incorrect_answers = []

        for item in submitted_answers:
            question = questions.get(item['question_id'])
            if not question:
                continue

            submitted_answer = item['answer'].strip()
            correct_answer = question.correct_answer.strip()

            if submitted_answer.lower() == correct_answer.lower():
                correct_count += 1
            else:
                incorrect_answers.append(
                    {
                        'question_id': question.id,
                        'question': question.question,
                        'submitted_answer': submitted_answer,
                        'correct_answer': question.correct_answer,
                    }
                )

        total_questions = len(submitted_answers)
        score = round((correct_count / total_questions) * 100)

        return Response(
            {
                'lesson_id': lesson.id,
                'score': score,
                'correct_answers': correct_count,
                'total_questions': total_questions,
                'incorrect_answers': incorrect_answers,
            }
        )


class CompleteLessonView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = CompleteLessonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        lesson = get_object_or_404(
            Lesson,
            id=serializer.validated_data['lesson_id'],
        )
        progress, _ = LessonProgress.objects.update_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'completed': True},
        )

        return Response(
            {
                'lesson_id': lesson.id,
                'completed': progress.completed,
                'message': 'Lesson marked as completed.',
            }
        )


class ProgressView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        personalized_lessons = Lesson.objects.filter(
            user=request.user,
            level=request.user.level,
        ).order_by('day_number')

        if personalized_lessons.exists():
            lessons = personalized_lessons
        else:
            lessons = Lesson.objects.filter(
                user__isnull=True,
                level=request.user.level,
            ).order_by('day_number')

        existing_progress = {
            progress.lesson_id: progress
            for progress in LessonProgress.objects.filter(
                user=request.user,
                lesson__in=lessons,
            ).select_related('lesson')
        }

        progress_items = []
        for lesson in lessons:
            progress = existing_progress.get(lesson.id)
            if not progress:
                progress = LessonProgress(
                    user=request.user,
                    lesson=lesson,
                    completed=False,
                )
            progress_items.append(progress)

        completed_count = sum(1 for item in progress_items if item.completed)
        total_lessons = len(progress_items)
        completion_percentage = (
            round((completed_count / total_lessons) * 100)
            if total_lessons
            else 0
        )

        return Response(
            {
                'level': request.user.level,
                'completed_lessons': completed_count,
                'total_lessons': total_lessons,
                'completion_percentage': completion_percentage,
                'progress': LessonProgressSerializer(progress_items, many=True).data,
            }
        )


class GenerateLessonScriptView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = GenerateLessonScriptSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        topic = serializer.validated_data['topic']
        level = serializer.validated_data.get('level', request.user.level)

        try:
            script = generate_lesson_script(topic=topic, level=level)
        except OpenAIError as exc:
            raise APIException(f'OpenAI script generation failed: {exc}') from exc

        lesson = None
        lesson_id = serializer.validated_data.get('lesson_id')
        if lesson_id:
            lesson = get_object_or_404(Lesson, id=lesson_id)

        if lesson and serializer.validated_data.get('save_to_lesson'):
            lesson.script = script
            lesson.save(update_fields=['script', 'updated_at'])

        vocabulary = []
        if lesson and serializer.validated_data.get('generate_vocabulary'):
            try:
                vocabulary = extract_vocabulary_from_script(
                    script=script,
                    level=level,
                )
            except (OpenAIError, ValueError) as exc:
                raise APIException(f'OpenAI vocabulary extraction failed: {exc}') from exc

            vocabulary = save_vocabulary_for_lesson(lesson, vocabulary)

        return Response(
            {
                'lesson_id': lesson.id if lesson else None,
                'topic': topic,
                'level': level,
                'script': script,
                'saved': bool(lesson and serializer.validated_data.get('save_to_lesson')),
                'vocabulary': LessonWordSerializer(vocabulary, many=True).data,
            }
        )


class ExtractVocabularyView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ExtractVocabularySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        lesson = None
        if serializer.validated_data.get('lesson_id'):
            lesson = get_object_or_404(
                Lesson,
                id=serializer.validated_data['lesson_id'],
            )

        script = serializer.validated_data.get('script') or lesson.script
        level = (
            serializer.validated_data.get('level')
            or (lesson.level if lesson else request.user.level)
        )


class GeneratePersonalizedRoadmapView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = GeneratePersonalizedRoadmapSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        latest_result = request.user.assessment_results.order_by('-created_at').first()
        if not latest_result:
            return Response(
                {'detail': 'Take the assessment before generating a roadmap.'},
                status=400,
            )

        try:
            lessons = create_personalized_roadmap(
                user=request.user,
                level=latest_result.level,
                score=latest_result.score,
                weak_areas=latest_result.weak_areas,
                lesson_count=serializer.validated_data['lesson_count'],
            )
        except (OpenAIError, ValueError) as exc:
            raise APIException(f'OpenAI roadmap generation failed: {exc}') from exc

        return Response(
            {
                'level': latest_result.level,
                'lessons': LessonSerializer(lessons, many=True).data,
            },
            status=201,
        )

        try:
            vocabulary = extract_vocabulary_from_script(
                script=script,
                level=level,
            )
        except (OpenAIError, ValueError) as exc:
            raise APIException(f'OpenAI vocabulary extraction failed: {exc}') from exc

        saved_words = []
        if lesson:
            saved_words = save_vocabulary_for_lesson(lesson, vocabulary)

        return Response(
            {
                'lesson_id': lesson.id if lesson else None,
                'vocabulary': (
                    LessonWordSerializer(saved_words, many=True).data
                    if lesson
                    else vocabulary
                ),
                'saved': bool(lesson),
            }
        )


def save_vocabulary_for_lesson(lesson, vocabulary):
    saved_words = []

    for item in vocabulary:
        lesson_word, _ = LessonWord.objects.update_or_create(
            lesson=lesson,
            word=item['word'],
            defaults={
                'meaning': item['meaning'],
                'example_sentence': item['example_sentence'],
            },
        )
        saved_words.append(lesson_word)

    return saved_words


def create_personalized_roadmap(user, level, score, weak_areas, lesson_count=7):
    roadmap = generate_personalized_roadmap(
        level=level,
        score=score,
        weak_areas=weak_areas,
        lesson_count=lesson_count,
    )

    Lesson.objects.filter(user=user, level=level).delete()
    created_lessons = []

    for index, item in enumerate(roadmap, start=1):
        audio_filename = f"lesson_{user.id}_{level.lower()}_{index}.mp3"
        try:
            content_url = generate_audio_for_script(item['video_transcript'], audio_filename)
        except Exception as e:
            print(f"Failed to generate audio for lesson {index}: {e}")
            content_url = ''

        lesson = Lesson.objects.create(
            user=user,
            level=level,
            day_number=item.get('day_number') or index,
            topic=item['topic'],
            scenario=item.get('scenario', ''),
            target_skill=item.get('target_skill', ''),
            content_url=content_url,
            script=item['video_transcript'],
            is_ai_generated=True,
        )
        save_vocabulary_for_lesson(lesson, item.get('vocabulary', []))
        created_lessons.append(lesson)

    return created_lessons
