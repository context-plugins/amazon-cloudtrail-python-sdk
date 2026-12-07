from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.query_status_list_queries_request import QueryStatusListQueriesRequestOrStr


class ListQueriesRequest(SdkBaseModel):
    event_data_store: str = Field(alias="EventDataStore")
    """The ARN (or the ID suffix of the ARN) of an event data store on which queries were run."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of queries to show on a page."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Use with EndTime to bound a ListQueries request, and limit its results to only those queries run within a
    specified time period."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """Use with StartTime to bound a ListQueries request, and limit its results to only those queries run within a
    specified time period."""

    query_status: Optional[QueryStatusListQueriesRequestOrStr] = Field(default=UNSET, alias="QueryStatus")
    """The status of queries that you want to return in results. Valid values for QueryStatus include QUEUED, RUNNING,
    FINISHED, FAILED, TIMED_OUT, or CANCELLED."""


class ListQueriesRequestDict(TypedDict):
    event_data_store: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    query_status: NotRequired[QueryStatusListQueriesRequestOrStr]
