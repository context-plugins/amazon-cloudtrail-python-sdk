from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInsightsData(str, Enum):
    CLOUD_TRAIL_20131101_LIST_INSIGHTS_DATA = "CloudTrail_20131101.ListInsightsData"

    __str__ = str.__str__


XAmzTargetListInsightsDataOrStr: TypeAlias = Annotated[
    XAmzTargetListInsightsData | str, open_enum_validator(XAmzTargetListInsightsData)
]
