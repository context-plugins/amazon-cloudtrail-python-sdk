from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudTrailDashboardApi(str, Enum):
    CLOUD_TRAIL_20131101_CREATE_DASHBOARD = "CloudTrail_20131101.CreateDashboard"

    __str__ = str.__str__


XAmzTargetAwsCloudTrailDashboardApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudTrailDashboardApi | str, open_enum_validator(XAmzTargetAwsCloudTrailDashboardApi)
]
