"""
URL configuration for speakify_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from users.views import (
    CompleteLessonView,
    ExtractVocabularyView,
    GenerateLessonScriptView,
    GeneratePersonalizedRoadmapView,
    LessonDetailView,
    PracticeQuestionListView,
    QuestionListView,
    RoadmapView,
    SubmitAssessmentView,
    ProgressView,
    SubmitPracticeView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('questions', QuestionListView.as_view(), name='questions-no-slash'),
    path('questions/', QuestionListView.as_view(), name='questions'),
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
    path('api/users/', include('users.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
