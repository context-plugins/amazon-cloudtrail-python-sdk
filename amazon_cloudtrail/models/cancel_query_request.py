from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelQueryRequest(SdkBaseModel):
    event_data_store: Optional[str] = Field(default=UNSET, alias="EventDataStore")
    """The ARN (or the ID suffix of the ARN) of an event data store on which the specified query is running."""

    query_id: str = Field(alias="QueryId")
    """The ID of the query that you want to cancel. The QueryId comes from the response of a StartQuery operation."""

    event_data_store_owner_account_id: Optional[str] = Field(default=UNSET, alias="EventDataStoreOwnerAccountId")
    """The account ID of the event data store owner."""


class CancelQueryRequestDict(TypedDict):
    event_data_store: NotRequired[str]
    query_id: str
    event_data_store_owner_account_id: NotRequired[str]
