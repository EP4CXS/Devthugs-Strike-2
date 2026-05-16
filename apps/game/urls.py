from django.urls import path

from .views.game_session_views import (
    EndSessionView,
    PauseSessionView,
    ResetStateView,
    RestartSessionView,
    ResumeSessionView,
    StartSessionView,
)
from .views.score_views import HighestScoreView, RecentScoresView, SaveScoreView


urlpatterns = [
    path("session/start/", StartSessionView.as_view()),
    path("session/pause/", PauseSessionView.as_view()),
    path("session/resume/", ResumeSessionView.as_view()),
    path("session/restart/", RestartSessionView.as_view()),
    path("session/end/", EndSessionView.as_view()),
    path("session/reset/", ResetStateView.as_view()),
    path("scores/save/", SaveScoreView.as_view()),
    path("scores/highest/", HighestScoreView.as_view()),
    path("scores/recent/", RecentScoresView.as_view()),
]
