from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTrail(str, Enum):
    CLOUD_TRAIL_20131101_GET_TRAIL = "CloudTrail_20131101.GetTrail"

    __str__ = str.__str__


XAmzTargetGetTrailOrStr: TypeAlias = Annotated[XAmzTargetGetTrail | str, open_enum_validator(XAmzTargetGetTrail)]
