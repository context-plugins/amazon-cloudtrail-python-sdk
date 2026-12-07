from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.query_status_query import QueryStatusQueryOrStr


class Query(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """The ID of a query."""

    query_status: Optional[QueryStatusQueryOrStr] = Field(default=UNSET, alias="QueryStatus")
    """The status of the query. This can be QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or CANCELLED."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The creation time of a query."""


class QueryDict(TypedDict):
    query_id: NotRequired[str]
    query_status: NotRequired[QueryStatusQueryOrStr]
    creation_time: NotRequired[RFC3339DateTime]
