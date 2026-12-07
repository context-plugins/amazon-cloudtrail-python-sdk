from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AuditEventResultEntry(SdkBaseModel):
    id: str
    """The original event ID from the source event."""

    event_id: str = Field(alias="eventID")
    """The event ID assigned by CloudTrail."""


class AuditEventResultEntryDict(TypedDict):
    id: str
    event_id: str
