from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class QueryStatisticsForDescribeQuery(SdkBaseModel):
    events_matched: Optional[int] = Field(default=UNSET, alias="EventsMatched")
    """The number of events that matched a query."""

    events_scanned: Optional[int] = Field(default=UNSET, alias="EventsScanned")
    """The number of events that the query scanned in the event data store."""

    bytes_scanned: Optional[int] = Field(default=UNSET, alias="BytesScanned")
    """The total bytes that the query scanned in the event data store. This value matches the number of bytes for which
    your account is billed for the query, unless the query is still running."""

    execution_time_in_millis: Optional[int] = Field(default=UNSET, alias="ExecutionTimeInMillis")
    """The query's run time, in milliseconds."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The creation time of the query."""


class QueryStatisticsForDescribeQueryDict(TypedDict):
    events_matched: NotRequired[int]
    events_scanned: NotRequired[int]
    bytes_scanned: NotRequired[int]
    execution_time_in_millis: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
