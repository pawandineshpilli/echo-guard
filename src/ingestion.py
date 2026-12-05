
from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class ConversationTurn(BaseModel):
    """Represents one message in a voice-agent conversation."""

    model_config = ConfigDict(str_strip_whitespace=True)

    speaker: Literal["user", "agent", "system"]
    content: str = Field(min_length=1, max_length=5000)
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class Conversation(BaseModel):
    """Validated representation of one complete call."""

    model_config = ConfigDict(str_strip_whitespace=True)

    call_id: str = Field(min_length=1, max_length=100)
    started_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    turns: list[ConversationTurn] = Field(min_length=1, max_length=500)
    metadata: dict[str, str] = Field(default_factory=dict)
