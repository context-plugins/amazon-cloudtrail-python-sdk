from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudTrailResourcePolicyApi(str, Enum):
    CLOUD_TRAIL_20131101_DELETE_RESOURCE_POLICY = "CloudTrail_20131101.DeleteResourcePolicy"

    __str__ = str.__str__


XAmzTargetAwsCloudTrailResourcePolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudTrailResourcePolicyApi | str, open_enum_validator(XAmzTargetAwsCloudTrailResourcePolicyApi)
]
