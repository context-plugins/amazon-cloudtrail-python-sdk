from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetEventDataStoreRequest(SdkBaseModel):
    event_data_store: str = Field(alias="EventDataStore")
    """The ARN (or ID suffix of the ARN) of the event data store about which you want information."""


class GetEventDataStoreRequestDict(TypedDict):
    event_data_store: str
