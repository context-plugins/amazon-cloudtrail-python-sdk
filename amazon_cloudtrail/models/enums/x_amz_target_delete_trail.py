from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTrail(str, Enum):
    CLOUD_TRAIL_20131101_DELETE_TRAIL = "CloudTrail_20131101.DeleteTrail"

    __str__ = str.__str__


XAmzTargetDeleteTrailOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTrail | str, open_enum_validator(XAmzTargetDeleteTrail)
]
