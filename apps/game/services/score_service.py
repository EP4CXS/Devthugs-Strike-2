from django.db.models import Max

from apps.game.models import GameSession, ScoreRecord


def save_score(session_id: str, player_name: str, score: int, timer_value: int, game_status: str) -> ScoreRecord:
    session = GameSession.objects.get(session_id=session_id)
    return ScoreRecord.objects.create(
        session=session,
        player_name=player_name,
        score=score,
        timer_value=timer_value,
        game_status=game_status,
    )


def get_highest_score() -> int:
    result = ScoreRecord.objects.aggregate(max_score=Max("score"))
    return result["max_score"] or 0


def get_recent_scores(limit: int = 10) -> list[ScoreRecord]:
    return list(ScoreRecord.objects.order_by("-created_at")[:limit])


def reset_game_state(session_id: str) -> None:
    session = GameSession.objects.get(session_id=session_id)
    session.scores.all().delete()
