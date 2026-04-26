from django.contrib.auth import authenticate, get_user_model
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from .models import (
    AssessmentResult,
    Lesson,
    LessonProgress,
    LessonQuestion,
    LessonWord,
    Question,
)

User = get_user_model()


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'name', 'email', 'level')


class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ('id', 'name', 'email', 'password')
        read_only_fields = ('id',)

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        user = authenticate(
            request=self.context.get('request'),
            username=email,
            password=password,
        )

        if not user:
            raise serializers.ValidationError('Invalid email or password.')
        if not user.is_active:
            raise serializers.ValidationError('This account is inactive.')

        attrs['user'] = user
        return attrs


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ('id', 'text', 'options')


class AnswerSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()
    answer = serializers.CharField()


class SubmitAssessmentSerializer(serializers.Serializer):
    answers = AnswerSerializer(many=True)

    def validate_answers(self, answers):
        if not answers:
            raise serializers.ValidationError('At least one answer is required.')

        return answers


class AssessmentResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssessmentResult
        fields = ('id', 'score', 'level', 'weak_areas', 'created_at')


class LessonSerializer(serializers.ModelSerializer):
    is_completed = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = (
            'id',
            'level',
            'day_number',
            'topic',
            'scenario',
            'target_skill',
            'content_url',
            'script',
            'is_ai_generated',
            'is_completed',
        )

    def get_is_completed(self, obj):
        progress_dict = self.context.get('progress_dict', {})
        return progress_dict.get(obj.id, False)


class LessonWordSerializer(serializers.ModelSerializer):
    class Meta:
        model = LessonWord
        fields = ('id', 'word', 'meaning', 'example_sentence')


class LessonDetailSerializer(serializers.ModelSerializer):
    vocabulary = LessonWordSerializer(source='words', many=True)

    class Meta:
        model = Lesson
        fields = (
            'id',
            'level',
            'day_number',
            'topic',
            'scenario',
            'target_skill',
            'content_url',
            'script',
            'vocabulary',
        )


class LessonQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = LessonQuestion
        fields = ('id', 'lesson', 'question', 'options')


class PracticeAnswerSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()
    answer = serializers.CharField()


class SubmitPracticeSerializer(serializers.Serializer):
    lesson_id = serializers.IntegerField()
    answers = PracticeAnswerSerializer(many=True)

    def validate_answers(self, answers):
        if not answers:
            raise serializers.ValidationError('At least one answer is required.')

        return answers


class CompleteLessonSerializer(serializers.Serializer):
    lesson_id = serializers.IntegerField()


class LessonProgressSerializer(serializers.ModelSerializer):
    lesson_id = serializers.IntegerField(source='lesson.id')
    day_number = serializers.IntegerField(source='lesson.day_number')
    topic = serializers.CharField(source='lesson.topic')
    level = serializers.CharField(source='lesson.level')

    class Meta:
        model = LessonProgress
        fields = (
            'lesson_id',
            'day_number',
            'topic',
            'level',
            'completed',
            'updated_at',
        )


class GenerateLessonScriptSerializer(serializers.Serializer):
    topic = serializers.CharField(max_length=255)
    level = serializers.ChoiceField(
        choices=User.Level.choices,
        default=User.Level.BEGINNER,
        required=False,
    )
    lesson_id = serializers.IntegerField(required=False)
    save_to_lesson = serializers.BooleanField(default=False, required=False)
    generate_vocabulary = serializers.BooleanField(default=False, required=False)


class ExtractVocabularySerializer(serializers.Serializer):
    lesson_id = serializers.IntegerField(required=False)
    script = serializers.CharField(required=False, allow_blank=False)
    level = serializers.ChoiceField(
        choices=User.Level.choices,
        required=False,
    )

    def validate(self, attrs):
        if not attrs.get('lesson_id') and not attrs.get('script'):
            raise serializers.ValidationError(
                'Provide either lesson_id or script.'
            )

        return attrs


class GeneratePersonalizedRoadmapSerializer(serializers.Serializer):
    lesson_count = serializers.IntegerField(default=7, min_value=3, max_value=14)
