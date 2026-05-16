from django.urls import path

from . import views


app_name = "game"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("category/<int:category_id>/start/", views.start_game, name="start_game"),
    path("session/<int:session_id>/", views.play_game, name="play"),
    path("session/<int:session_id>/guess/", views.guess_letter, name="guess_letter"),
    path("session/<int:session_id>/result/", views.game_result, name="result"),
]
