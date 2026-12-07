from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSearchSampleQueries(str, Enum):
    CLOUD_TRAIL_20131101_SEARCH_SAMPLE_QUERIES = "CloudTrail_20131101.SearchSampleQueries"

    __str__ = str.__str__


XAmzTargetSearchSampleQueriesOrStr: TypeAlias = Annotated[
    XAmzTargetSearchSampleQueries | str, open_enum_validator(XAmzTargetSearchSampleQueries)
]
