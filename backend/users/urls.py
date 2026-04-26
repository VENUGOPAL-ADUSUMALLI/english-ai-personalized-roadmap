from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    CompleteLessonView,
    ExtractVocabularyView,
    GenerateLessonScriptView,
    GeneratePersonalizedRoadmapView,
    LoginView,
    LessonDetailView,
    PracticeQuestionListView,
    QuestionListView,
    RoadmapView,
    SignupView,
    SubmitAssessmentView,
    SubmitPracticeView,
    ProgressView,
    health_check,
)


urlpatterns = [
    path('health/', health_check, name='users-health-check'),
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('roadmap', RoadmapView.as_view(), name='roadmap-no-slash'),
    path('roadmap/', RoadmapView.as_view(), name='roadmap'),
    path('lesson/<int:lesson_id>', LessonDetailView.as_view(), name='lesson-detail-no-slash'),
    path('lesson/<int:lesson_id>/', LessonDetailView.as_view(), name='lesson-detail'),
    path('practice/<int:lesson_id>', PracticeQuestionListView.as_view(), name='practice-no-slash'),
    path('practice/<int:lesson_id>/', PracticeQuestionListView.as_view(), name='practice'),
    path('submit-practice', SubmitPracticeView.as_view(), name='submit-practice-no-slash'),
    path('submit-practice/', SubmitPracticeView.as_view(), name='submit-practice'),
    path('complete-lesson', CompleteLessonView.as_view(), name='complete-lesson-no-slash'),
    path('complete-lesson/', CompleteLessonView.as_view(), name='complete-lesson'),
    path('progress', ProgressView.as_view(), name='progress-no-slash'),
    path('progress/', ProgressView.as_view(), name='progress'),
    path(
        'generate-lesson-script',
        GenerateLessonScriptView.as_view(),
        name='generate-lesson-script-no-slash',
    ),
    path(
        'generate-lesson-script/',
        GenerateLessonScriptView.as_view(),
        name='generate-lesson-script',
    ),
    path(
        'extract-vocabulary',
        ExtractVocabularyView.as_view(),
        name='extract-vocabulary-no-slash',
    ),
    path(
        'extract-vocabulary/',
        ExtractVocabularyView.as_view(),
        name='extract-vocabulary',
    ),
    path(
        'generate-personalized-roadmap',
        GeneratePersonalizedRoadmapView.as_view(),
        name='generate-personalized-roadmap-no-slash',
    ),
    path(
        'generate-personalized-roadmap/',
        GeneratePersonalizedRoadmapView.as_view(),
        name='generate-personalized-roadmap',
    ),
    path('questions', QuestionListView.as_view(), name='questions-no-slash'),
    path('questions/', QuestionListView.as_view(), name='questions'),
    path(
        'submit-assessment',
        SubmitAssessmentView.as_view(),
        name='submit-assessment-no-slash',
    ),
    path(
        'submit-assessment/',
        SubmitAssessmentView.as_view(),
        name='submit-assessment',
    ),
]
