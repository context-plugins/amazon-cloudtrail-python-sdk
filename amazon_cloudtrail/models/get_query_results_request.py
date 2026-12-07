from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetQueryResultsRequest(SdkBaseModel):
    event_data_store: Optional[str] = Field(default=UNSET, alias="EventDataStore")
    """The ARN (or ID suffix of the ARN) of the event data store against which the query was run."""

    query_id: str = Field(alias="QueryId")
    """The ID of the query for which you want to get results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of query results."""

    max_query_results: Optional[int] = Field(default=UNSET, alias="MaxQueryResults")
    """The maximum number of query results to display on a single page."""

    event_data_store_owner_account_id: Optional[str] = Field(default=UNSET, alias="EventDataStoreOwnerAccountId")
    """The account ID of the event data store owner."""


class GetQueryResultsRequestDict(TypedDict):
    event_data_store: NotRequired[str]
    query_id: str
    next_token: NotRequired[str]
    max_query_results: NotRequired[int]
    event_data_store_owner_account_id: NotRequired[str]
