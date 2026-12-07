from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_status import QueryStatusOrStr
from .query_statistics import QueryStatistics, QueryStatisticsDict


class GetQueryResultsResponse(SdkBaseModel):
    query_status: Optional[QueryStatusOrStr] = Field(default=UNSET, alias="QueryStatus")
    """The status of the query. Values include QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or CANCELLED."""

    query_statistics: Optional[QueryStatistics] = Field(default=UNSET, alias="QueryStatistics")
    query_result_rows: Optional[list[list[str]]] = Field(default=UNSET, alias="QueryResultRows")
    """Contains the individual event results of the query."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of query results."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message returned if a query failed."""


class GetQueryResultsResponseDict(TypedDict):
    query_status: NotRequired[QueryStatusOrStr]
    query_statistics: NotRequired[QueryStatisticsDict]
    query_result_rows: NotRequired[list[list[str]]]
    next_token: NotRequired[str]
    error_message: NotRequired[str]
