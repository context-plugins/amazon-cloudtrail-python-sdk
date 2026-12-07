from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryStatusQuery(str, Enum):
    """The status of the query. This can be QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or CANCELLED."""

    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    FINISHED = "FINISHED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


QueryStatusQueryOrStr: TypeAlias = Annotated[QueryStatusQuery | str, open_enum_validator(QueryStatusQuery)]
