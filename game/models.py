from django.conf import settings
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Word(models.Model):
    word_text = models.CharField(max_length=120)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="words")

    class Meta:
        ordering = ["word_text"]
        unique_together = ("word_text", "category")

    def __str__(self) -> str:
        return f"{self.word_text} ({self.category})"


class GameSession(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="game_sessions")
    word = models.ForeignKey(Word, on_delete=models.CASCADE, related_name="sessions")
    guessed_letters = models.JSONField(default=list, blank=True)
    remaining_attempts = models.PositiveSmallIntegerField(default=6)
    is_completed = models.BooleanField(default=False)
    won = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.user} - {self.word}"
