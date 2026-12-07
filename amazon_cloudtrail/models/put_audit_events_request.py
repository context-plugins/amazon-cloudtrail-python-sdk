from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .audit_event import AuditEvent, AuditEventDict


class PutAuditEventsRequest(SdkBaseModel):
    audit_events: list[AuditEvent] = Field(alias="auditEvents")
    """The JSON payload of events that you want to ingest. You can also point to the JSON event payload in a file."""


class PutAuditEventsRequestDict(TypedDict):
    audit_events: list[AuditEventDict]
