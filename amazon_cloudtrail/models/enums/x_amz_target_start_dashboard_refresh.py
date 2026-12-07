from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartDashboardRefresh(str, Enum):
    CLOUD_TRAIL_20131101_START_DASHBOARD_REFRESH = "CloudTrail_20131101.StartDashboardRefresh"

    __str__ = str.__str__


XAmzTargetStartDashboardRefreshOrStr: TypeAlias = Annotated[
    XAmzTargetStartDashboardRefresh | str, open_enum_validator(XAmzTargetStartDashboardRefresh)
]
