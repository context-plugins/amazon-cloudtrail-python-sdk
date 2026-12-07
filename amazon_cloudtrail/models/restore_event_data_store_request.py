from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RestoreEventDataStoreRequest(SdkBaseModel):
    event_data_store: str = Field(alias="EventDataStore")
    """The ARN (or the ID suffix of the ARN) of the event data store that you want to restore."""


class RestoreEventDataStoreRequestDict(TypedDict):
    event_data_store: str
