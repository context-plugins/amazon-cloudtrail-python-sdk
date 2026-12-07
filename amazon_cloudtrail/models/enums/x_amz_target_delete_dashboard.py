from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDashboard(str, Enum):
    CLOUD_TRAIL_20131101_DELETE_DASHBOARD = "CloudTrail_20131101.DeleteDashboard"

    __str__ = str.__str__


XAmzTargetDeleteDashboardOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDashboard | str, open_enum_validator(XAmzTargetDeleteDashboard)
]
