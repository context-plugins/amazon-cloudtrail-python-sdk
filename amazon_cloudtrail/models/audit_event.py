from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuditEvent(SdkBaseModel):
    id: str
    """The original event ID from the source event."""

    event_data: str = Field(alias="eventData")
    """The content of an audit event that comes from the event, such as userIdentity, userAgent, and eventSource."""

    event_data_checksum: Optional[str] = Field(default=UNSET, alias="eventDataChecksum")
    """A checksum is a base64-SHA256 algorithm that helps you verify that CloudTrail receives the event that matches
    with the checksum. Calculate the checksum by running a command like the following: printf %s $eventdata | openssl
    dgst -binary -sha256 | base64"""


class AuditEventDict(TypedDict):
    id: str
    event_data: str
    event_data_checksum: NotRequired[str]
