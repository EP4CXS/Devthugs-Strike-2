from rest_framework import serializers

from .models import GameSession, ScoreRecord


class GameSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameSession
        fields = ["session_id", "player_name", "status", "started_at", "ended_at"]


class ScoreRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScoreRecord
        fields = ["id", "session", "player_name", "score", "timer_value", "game_status", "created_at"]
