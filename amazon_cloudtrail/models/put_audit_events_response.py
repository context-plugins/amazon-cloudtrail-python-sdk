from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .audit_event_result_entry import AuditEventResultEntry, AuditEventResultEntryDict
from .result_error_entry import ResultErrorEntry, ResultErrorEntryDict


class PutAuditEventsResponse(SdkBaseModel):
    successful: list[AuditEventResultEntry]
    """Lists events in the provided event payload that were successfully ingested into CloudTrail."""

    failed: list[ResultErrorEntry]
    """Lists events in the provided event payload that could not be ingested into CloudTrail, and includes the error
    code and error message returned for events that could not be ingested."""


class PutAuditEventsResponseDict(TypedDict):
    successful: list[AuditEventResultEntryDict]
    failed: list[ResultErrorEntryDict]
