from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutInsightSelectors(str, Enum):
    CLOUD_TRAIL_20131101_PUT_INSIGHT_SELECTORS = "CloudTrail_20131101.PutInsightSelectors"

    __str__ = str.__str__


XAmzTargetPutInsightSelectorsOrStr: TypeAlias = Annotated[
    XAmzTargetPutInsightSelectors | str, open_enum_validator(XAmzTargetPutInsightSelectors)
]
