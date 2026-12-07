from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class IngestionStatus(SdkBaseModel):
    latest_ingestion_success_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestIngestionSuccessTime")
    """The time stamp of the most recent successful ingestion of events for the channel."""

    latest_ingestion_success_event_id: Optional[str] = Field(default=UNSET, alias="LatestIngestionSuccessEventID")
    """The event ID of the most recent successful ingestion of events."""

    latest_ingestion_error_code: Optional[str] = Field(default=UNSET, alias="LatestIngestionErrorCode")
    """The error code for the most recent failure to ingest events."""

    latest_ingestion_attempt_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestIngestionAttemptTime")
    """The time stamp of the most recent attempt to ingest events on the channel."""

    latest_ingestion_attempt_event_id: Optional[str] = Field(default=UNSET, alias="LatestIngestionAttemptEventID")
    """The event ID of the most recent attempt to ingest events."""


class IngestionStatusDict(TypedDict):
    latest_ingestion_success_time: NotRequired[RFC3339DateTime]
    latest_ingestion_success_event_id: NotRequired[str]
    latest_ingestion_error_code: NotRequired[str]
    latest_ingestion_attempt_time: NotRequired[RFC3339DateTime]
    latest_ingestion_attempt_event_id: NotRequired[str]
