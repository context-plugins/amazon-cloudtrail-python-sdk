from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTrails(str, Enum):
    CLOUD_TRAIL_20131101_LIST_TRAILS = "CloudTrail_20131101.ListTrails"

    __str__ = str.__str__


XAmzTargetListTrailsOrStr: TypeAlias = Annotated[XAmzTargetListTrails | str, open_enum_validator(XAmzTargetListTrails)]
