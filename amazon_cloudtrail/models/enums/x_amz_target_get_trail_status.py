from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTrailStatus(str, Enum):
    CLOUD_TRAIL_20131101_GET_TRAIL_STATUS = "CloudTrail_20131101.GetTrailStatus"

    __str__ = str.__str__


XAmzTargetGetTrailStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetTrailStatus | str, open_enum_validator(XAmzTargetGetTrailStatus)
]
