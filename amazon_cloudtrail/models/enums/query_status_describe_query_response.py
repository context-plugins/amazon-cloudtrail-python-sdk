from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryStatusDescribeQueryResponse(str, Enum):
    """The status of a query. Values for QueryStatus include QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or
    CANCELLED"""

    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    FINISHED = "FINISHED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


QueryStatusDescribeQueryResponseOrStr: TypeAlias = Annotated[
    QueryStatusDescribeQueryResponse | str, open_enum_validator(QueryStatusDescribeQueryResponse)
]
