from django.db import models


class GameSession(models.Model):
    ACTION_STATUS = [
        ("started", "Started"),
        ("paused", "Paused"),
        ("running", "Running"),
        ("restarted", "Restarted"),
        ("ended", "Ended"),
    ]

    session_id = models.CharField(max_length=64, unique=True)
    player_name = models.CharField(max_length=64)
    status = models.CharField(max_length=24, choices=ACTION_STATUS, default="started")
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(blank=True, null=True)


class ScoreRecord(models.Model):
    session = models.ForeignKey(GameSession, on_delete=models.CASCADE, related_name="scores")
    player_name = models.CharField(max_length=64)
    score = models.PositiveIntegerField(default=0)
    timer_value = models.PositiveIntegerField(default=0)
    game_status = models.CharField(max_length=24, default="ended")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-score", "-created_at"]
