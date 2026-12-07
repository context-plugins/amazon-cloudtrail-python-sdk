from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudTrailTagApi(str, Enum):
    CLOUD_TRAIL_20131101_ADD_TAGS = "CloudTrail_20131101.AddTags"

    __str__ = str.__str__


XAmzTargetAwsCloudTrailTagApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudTrailTagApi | str, open_enum_validator(XAmzTargetAwsCloudTrailTagApi)
]
