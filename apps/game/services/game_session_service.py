from uuid import uuid4
from django.utils import timezone

from apps.game.models import GameSession


STATUS_BY_ACTION = {
    "start": "started",
    "pause": "paused",
    "resume": "running",
    "restart": "restarted",
    "end": "ended",
    "reset": "started",
}


def start_session(player_name: str) -> GameSession:
    return GameSession.objects.create(
        session_id=uuid4().hex,
        player_name=player_name,
        status="started",
    )


def update_session_action(session_id: str, action: str) -> GameSession:
    session = GameSession.objects.get(session_id=session_id)
    session.status = STATUS_BY_ACTION[action]
    if action == "end":
        session.ended_at = timezone.now()
    elif action in {"restart", "reset", "resume", "pause"}:
        session.ended_at = None
    session.save(update_fields=["status", "ended_at"])
    return session
