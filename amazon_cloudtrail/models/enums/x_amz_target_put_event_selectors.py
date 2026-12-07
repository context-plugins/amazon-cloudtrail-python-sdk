from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutEventSelectors(str, Enum):
    CLOUD_TRAIL_20131101_PUT_EVENT_SELECTORS = "CloudTrail_20131101.PutEventSelectors"

    __str__ = str.__str__


XAmzTargetPutEventSelectorsOrStr: TypeAlias = Annotated[
    XAmzTargetPutEventSelectors | str, open_enum_validator(XAmzTargetPutEventSelectors)
]
