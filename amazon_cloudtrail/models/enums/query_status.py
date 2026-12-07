from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryStatus(str, Enum):
    """The status of the query. Values include QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or CANCELLED."""

    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    FINISHED = "FINISHED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


QueryStatusOrStr: TypeAlias = Annotated[QueryStatus | str, open_enum_validator(QueryStatus)]
