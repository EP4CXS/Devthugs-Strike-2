from dataclasses import dataclass


VALID_ACTIONS = {"start", "pause", "resume", "restart", "end", "reset"}


@dataclass
class SessionActionRequest:
    session_id: str
    action: str
    current_score: int
    timer_value: int

    @classmethod
    def from_payload(cls, payload: dict) -> "SessionActionRequest":
        session_id = str(payload.get("session_id", "")).strip()
        action = str(payload.get("action", "")).strip().lower()
        current_score = int(payload.get("current_score", 0))
        timer_value = int(payload.get("timer_value", 0))

        if not session_id:
            raise ValueError("session_id is required")
        if action not in VALID_ACTIONS:
            raise ValueError("invalid action")
        if current_score < 0 or timer_value < 0:
            raise ValueError("score/timer cannot be negative")

        return cls(session_id=session_id, action=action, current_score=current_score, timer_value=timer_value)


@dataclass
class StartSessionRequest:
    player_name: str

    @classmethod
    def from_payload(cls, payload: dict) -> "StartSessionRequest":
        player_name = str(payload.get("player_name", "")).strip() or "Player"
        return cls(player_name=player_name)
