import random
import string

from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import LetterGuessForm
from .models import Category, GameSession, Word


def _masked_word(word_text: str, guessed_letters: list[str]) -> str:
    guessed = {letter.lower() for letter in guessed_letters}
    masked_parts = []
    for character in word_text:
        if character.isalpha():
            masked_parts.append(character if character.lower() in guessed else "_")
        else:
            masked_parts.append(character)
    return " ".join(masked_parts)


def _letters_available(guessed_letters: list[str]) -> list[str]:
    guessed = {letter.lower() for letter in guessed_letters}
    return [letter for letter in string.ascii_uppercase if letter.lower() not in guessed]


def _resolve_session_state(game_session: GameSession) -> None:
    letters = [letter.lower() for letter in game_session.guessed_letters]
    word_letters = {
        character.lower()
        for character in game_session.word.word_text
        if character.isalpha()
    }
    if word_letters.issubset(set(letters)):
        game_session.is_completed = True
        game_session.won = True
        game_session.save(update_fields=["is_completed", "won"])


@login_required
def dashboard(request):
    categories = Category.objects.annotate(word_count=Count("words")).filter(word_count__gt=0)
    recent_sessions = request.user.game_sessions.select_related("word", "word__category")[:5]
    return render(
        request,
        "game/dashboard.html",
        {
            "categories": categories,
            "recent_sessions": recent_sessions,
        },
    )


@login_required
def start_game(request, category_id: int):
    category = get_object_or_404(Category, pk=category_id)
    words = list(category.words.all())
    if not words:
        raise Http404("No words are available for this category.")

    word = random.choice(words)
    game_session = GameSession.objects.create(user=request.user, word=word)
    return redirect(reverse("game:play", kwargs={"session_id": game_session.id}))


@login_required
def play_game(request, session_id: int):
    game_session = get_object_or_404(
        GameSession.objects.select_related("word", "word__category"),
        pk=session_id,
        user=request.user,
    )

    _resolve_session_state(game_session)

    if game_session.is_completed:
        return redirect(reverse("game:result", kwargs={"session_id": game_session.id}))

    return render(
        request,
        "game/active_game.html",
        {
            "game_session": game_session,
            "masked_word": _masked_word(game_session.word.word_text, game_session.guessed_letters),
            "available_letters": _letters_available(game_session.guessed_letters),
            "attempts_left": game_session.remaining_attempts,
            "letter_form": LetterGuessForm(),
        },
    )


@login_required
def guess_letter(request, session_id: int):
    if request.method != "POST":
        return redirect(reverse("game:play", kwargs={"session_id": session_id}))

    game_session = get_object_or_404(GameSession, pk=session_id, user=request.user)
    if game_session.is_completed:
        return redirect(reverse("game:result", kwargs={"session_id": game_session.id}))

    form = LetterGuessForm(request.POST)
    if not form.is_valid():
        return redirect(reverse("game:play", kwargs={"session_id": game_session.id}))

    letter = form.cleaned_data["letter"].strip().lower()
    if not letter or letter in game_session.guessed_letters:
        return redirect(reverse("game:play", kwargs={"session_id": game_session.id}))

    game_session.guessed_letters.append(letter)

    if letter not in game_session.word.word_text.lower():
        game_session.remaining_attempts = max(game_session.remaining_attempts - 1, 0)

    if game_session.remaining_attempts == 0:
        game_session.is_completed = True
        game_session.won = False
    else:
        _resolve_session_state(game_session)

    game_session.save()
    if game_session.is_completed:
        return redirect(reverse("game:result", kwargs={"session_id": game_session.id}))

    return redirect(reverse("game:play", kwargs={"session_id": game_session.id}))


@login_required
def game_result(request, session_id: int):
    game_session = get_object_or_404(
        GameSession.objects.select_related("word", "word__category"),
        pk=session_id,
        user=request.user,
    )
    if not game_session.is_completed:
        return redirect(reverse("game:play", kwargs={"session_id": game_session.id}))

    return render(
        request,
        "game/result.html",
        {
            "game_session": game_session,
            "masked_word": _masked_word(game_session.word.word_text, game_session.guessed_letters),
            "category": game_session.word.category,
        },
    )
