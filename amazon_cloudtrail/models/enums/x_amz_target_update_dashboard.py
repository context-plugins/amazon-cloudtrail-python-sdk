from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDashboard(str, Enum):
    CLOUD_TRAIL_20131101_UPDATE_DASHBOARD = "CloudTrail_20131101.UpdateDashboard"

    __str__ = str.__str__


XAmzTargetUpdateDashboardOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDashboard | str, open_enum_validator(XAmzTargetUpdateDashboard)
]
