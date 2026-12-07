from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryStatusListQueriesRequest(str, Enum):
    """The status of queries that you want to return in results. Valid values for QueryStatus include QUEUED, RUNNING,
    FINISHED, FAILED, TIMED_OUT, or CANCELLED."""

    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    FINISHED = "FINISHED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


QueryStatusListQueriesRequestOrStr: TypeAlias = Annotated[
    QueryStatusListQueriesRequest | str, open_enum_validator(QueryStatusListQueriesRequest)
]
