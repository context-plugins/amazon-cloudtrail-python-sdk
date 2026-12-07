from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListQueries(str, Enum):
    CLOUD_TRAIL_20131101_LIST_QUERIES = "CloudTrail_20131101.ListQueries"

    __str__ = str.__str__


XAmzTargetListQueriesOrStr: TypeAlias = Annotated[
    XAmzTargetListQueries | str, open_enum_validator(XAmzTargetListQueries)
]
