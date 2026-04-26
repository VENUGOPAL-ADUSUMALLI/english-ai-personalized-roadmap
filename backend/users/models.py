from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.db import models


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('The email field is required.')

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    class Level(models.TextChoices):
        BEGINNER = 'Beginner', 'Beginner'
        INTERMEDIATE = 'Intermediate', 'Intermediate'
        ADVANCED = 'Advanced', 'Advanced'

    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    level = models.CharField(
        max_length=20,
        choices=Level.choices,
        default=Level.BEGINNER,
    )
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']

    def __str__(self):
        return self.email


class Question(models.Model):
    text = models.TextField()
    level = models.CharField(
        max_length=20,
        choices=User.Level.choices,
        default=User.Level.BEGINNER,
    )
    options = models.JSONField(default=list)
    correct_answer = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.text[:80]


class AssessmentResult(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='assessment_results',
    )
    score = models.PositiveIntegerField()
    level = models.CharField(
        max_length=20,
        choices=User.Level.choices,
    )
    weak_areas = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.email} - {self.score}'


class Lesson(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='personalized_lessons',
        blank=True,
        null=True,
    )
    level = models.CharField(
        max_length=20,
        choices=User.Level.choices,
    )
    day_number = models.PositiveIntegerField()
    topic = models.CharField(max_length=255)
    scenario = models.CharField(max_length=255, blank=True)
    target_skill = models.CharField(max_length=120, blank=True)
    content_url = models.URLField(max_length=500, blank=True)
    script = models.TextField()
    is_ai_generated = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('level', 'day_number')

    def __str__(self):
        return f'{self.level} Day {self.day_number}: {self.topic}'


class LessonWord(models.Model):
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name='words',
    )
    word = models.CharField(max_length=100)
    meaning = models.TextField()
    example_sentence = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('lesson__day_number', 'word')
        unique_together = ('lesson', 'word')

    def __str__(self):
        return self.word


class LessonQuestion(models.Model):
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name='questions',
    )
    question = models.TextField()
    options = models.JSONField(default=list)
    correct_answer = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('lesson__day_number', 'id')

    def __str__(self):
        return self.question[:80]


class LessonProgress(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='lesson_progress',
    )
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name='progress_records',
    )
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'lesson')
        ordering = ('lesson__day_number',)

    def __str__(self):
        status = 'completed' if self.completed else 'in progress'
        return f'{self.user.email} - {self.lesson.topic} ({status})'
