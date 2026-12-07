from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetQueryResults(str, Enum):
    CLOUD_TRAIL_20131101_GET_QUERY_RESULTS = "CloudTrail_20131101.GetQueryResults"

    __str__ = str.__str__


XAmzTargetGetQueryResultsOrStr: TypeAlias = Annotated[
    XAmzTargetGetQueryResults | str, open_enum_validator(XAmzTargetGetQueryResults)
]
