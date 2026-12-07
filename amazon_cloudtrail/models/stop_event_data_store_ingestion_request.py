from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopEventDataStoreIngestionRequest(SdkBaseModel):
    event_data_store: str = Field(alias="EventDataStore")
    """The ARN (or ID suffix of the ARN) of the event data store for which you want to stop ingestion."""


class StopEventDataStoreIngestionRequestDict(TypedDict):
    event_data_store: str
