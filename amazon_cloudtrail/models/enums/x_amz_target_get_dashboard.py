from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDashboard(str, Enum):
    CLOUD_TRAIL_20131101_GET_DASHBOARD = "CloudTrail_20131101.GetDashboard"

    __str__ = str.__str__


XAmzTargetGetDashboardOrStr: TypeAlias = Annotated[
    XAmzTargetGetDashboard | str, open_enum_validator(XAmzTargetGetDashboard)
]
