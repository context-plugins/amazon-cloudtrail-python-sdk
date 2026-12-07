from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeQueryRequest(SdkBaseModel):
    event_data_store: Optional[str] = Field(default=UNSET, alias="EventDataStore")
    """The ARN (or the ID suffix of the ARN) of an event data store on which the specified query was run."""

    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """The query ID."""

    query_alias: Optional[str] = Field(default=UNSET, alias="QueryAlias")
    """The alias that identifies a query template."""

    refresh_id: Optional[str] = Field(default=UNSET, alias="RefreshId")
    """The ID of the dashboard refresh."""

    event_data_store_owner_account_id: Optional[str] = Field(default=UNSET, alias="EventDataStoreOwnerAccountId")
    """The account ID of the event data store owner."""


class DescribeQueryRequestDict(TypedDict):
    event_data_store: NotRequired[str]
    query_id: NotRequired[str]
    query_alias: NotRequired[str]
    refresh_id: NotRequired[str]
    event_data_store_owner_account_id: NotRequired[str]
