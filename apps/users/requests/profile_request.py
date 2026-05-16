from dataclasses import dataclass


@dataclass
class ProfileRequest:
    display_name: str

    @classmethod
    def from_payload(cls, payload: dict) -> "ProfileRequest":
        display_name = str(payload.get("display_name", "")).strip()
        if not display_name:
            raise ValueError("display_name is required")
        return cls(display_name=display_name)
