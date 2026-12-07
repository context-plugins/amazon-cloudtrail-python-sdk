from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEventDataStoreRequest(SdkBaseModel):
    event_data_store: str = Field(alias="EventDataStore")
    """The ARN (or the ID suffix of the ARN) of the event data store to delete."""


class DeleteEventDataStoreRequestDict(TypedDict):
    event_data_store: str
