from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_data_store import EventDataStore, EventDataStoreDict


class ListEventDataStoresResponse(SdkBaseModel):
    event_data_stores: Optional[list[EventDataStore]] = Field(default=UNSET, alias="EventDataStores")
    """Contains information about event data stores in the account, in the current Region."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of results."""


class ListEventDataStoresResponseDict(TypedDict):
    event_data_stores: NotRequired[list[EventDataStoreDict]]
    next_token: NotRequired[str]
