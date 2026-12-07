from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEventSelectors(str, Enum):
    CLOUD_TRAIL_20131101_GET_EVENT_SELECTORS = "CloudTrail_20131101.GetEventSelectors"

    __str__ = str.__str__


XAmzTargetGetEventSelectorsOrStr: TypeAlias = Annotated[
    XAmzTargetGetEventSelectors | str, open_enum_validator(XAmzTargetGetEventSelectors)
]
