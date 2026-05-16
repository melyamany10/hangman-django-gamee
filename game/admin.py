from django.contrib import admin

from .models import Category, GameSession, Word


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Word)
class WordAdmin(admin.ModelAdmin):
    list_display = ("word_text", "category")
    search_fields = ("word_text",)
    list_filter = ("category",)


@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):
    list_display = ("user", "word", "remaining_attempts", "is_completed", "won", "created_at")
    list_filter = ("is_completed", "won", "created_at")
    search_fields = ("user__email", "word__word_text")
