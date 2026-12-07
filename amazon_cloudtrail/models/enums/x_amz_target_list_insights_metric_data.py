from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInsightsMetricData(str, Enum):
    CLOUD_TRAIL_20131101_LIST_INSIGHTS_METRIC_DATA = "CloudTrail_20131101.ListInsightsMetricData"

    __str__ = str.__str__


XAmzTargetListInsightsMetricDataOrStr: TypeAlias = Annotated[
    XAmzTargetListInsightsMetricData | str, open_enum_validator(XAmzTargetListInsightsMetricData)
]
