from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import (
    AssessmentResult,
    Lesson,
    LessonProgress,
    LessonQuestion,
    LessonWord,
    Question,
    User,
)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    ordering = ('email',)
    list_display = ('email', 'name', 'level', 'is_staff', 'is_active')
    list_filter = ('level', 'is_staff', 'is_active', 'is_superuser')
    search_fields = ('email', 'name')

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('name', 'level')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login',)}),
    )
    add_fieldsets = (
        (
            None,
            {
                'classes': ('wide',),
                'fields': ('email', 'name', 'level', 'password1', 'password2'),
            },
        ),
    )


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'correct_answer', 'created_at')
    search_fields = ('text', 'correct_answer')


@admin.register(AssessmentResult)
class AssessmentResultAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'score', 'level', 'created_at')
    list_filter = ('level', 'created_at')
    search_fields = ('user__email', 'user__name')


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'level', 'day_number', 'topic', 'is_ai_generated')
    list_filter = ('level', 'is_ai_generated')
    search_fields = ('topic', 'scenario', 'target_skill', 'script')


@admin.register(LessonWord)
class LessonWordAdmin(admin.ModelAdmin):
    list_display = ('id', 'lesson', 'word', 'meaning')
    list_filter = ('lesson__level',)
    search_fields = ('word', 'meaning', 'example_sentence')


@admin.register(LessonQuestion)
class LessonQuestionAdmin(admin.ModelAdmin):
    list_display = ('id', 'lesson', 'question', 'correct_answer')
    list_filter = ('lesson__level',)
    search_fields = ('question', 'correct_answer')


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'lesson', 'completed', 'updated_at')
    list_filter = ('completed', 'lesson__level')
    search_fields = ('user__email', 'user__name', 'lesson__topic')
