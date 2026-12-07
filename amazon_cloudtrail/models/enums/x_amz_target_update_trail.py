from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTrail(str, Enum):
    CLOUD_TRAIL_20131101_UPDATE_TRAIL = "CloudTrail_20131101.UpdateTrail"

    __str__ = str.__str__


XAmzTargetUpdateTrailOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTrail | str, open_enum_validator(XAmzTargetUpdateTrail)
]
