from dataclasses import dataclass


@dataclass
class ScoreRequest:
    session_id: str
    player_name: str
    score: int
    timer_value: int
    game_status: str

    @classmethod
    def from_payload(cls, payload: dict) -> "ScoreRequest":
        session_id = str(payload.get("session_id", "")).strip()
        player_name = str(payload.get("player_name", "")).strip() or "Player"
        score = int(payload.get("score", 0))
        timer_value = int(payload.get("timer_value", 0))
        game_status = str(payload.get("game_status", "ended")).strip() or "ended"

        if not session_id:
            raise ValueError("session_id is required")
        if score < 0:
            raise ValueError("score cannot be negative")
        if timer_value < 0:
            raise ValueError("timer_value cannot be negative")

        return cls(
            session_id=session_id,
            player_name=player_name,
            score=score,
            timer_value=timer_value,
            game_status=game_status,
        )
