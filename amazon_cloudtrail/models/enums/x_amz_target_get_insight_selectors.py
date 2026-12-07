from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInsightSelectors(str, Enum):
    CLOUD_TRAIL_20131101_GET_INSIGHT_SELECTORS = "CloudTrail_20131101.GetInsightSelectors"

    __str__ = str.__str__


XAmzTargetGetInsightSelectorsOrStr: TypeAlias = Annotated[
    XAmzTargetGetInsightSelectors | str, open_enum_validator(XAmzTargetGetInsightSelectors)
]
