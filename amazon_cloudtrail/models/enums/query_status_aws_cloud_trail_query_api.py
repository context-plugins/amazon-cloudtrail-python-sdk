from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryStatusAwsCloudTrailQueryApi(str, Enum):
    """Shows the status of a query after a CancelQuery request. Typically, the values shown are either RUNNING or
    CANCELLED."""

    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    FINISHED = "FINISHED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


QueryStatusAwsCloudTrailQueryApiOrStr: TypeAlias = Annotated[
    QueryStatusAwsCloudTrailQueryApi | str, open_enum_validator(QueryStatusAwsCloudTrailQueryApi)
]
