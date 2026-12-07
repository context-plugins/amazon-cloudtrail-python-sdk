from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudTrailTrailsApi(str, Enum):
    CLOUD_TRAIL_20131101_CREATE_TRAIL = "CloudTrail_20131101.CreateTrail"

    __str__ = str.__str__


XAmzTargetAwsCloudTrailTrailsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudTrailTrailsApi | str, open_enum_validator(XAmzTargetAwsCloudTrailTrailsApi)
]
