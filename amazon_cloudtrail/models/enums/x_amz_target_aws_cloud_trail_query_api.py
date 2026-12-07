from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudTrailQueryApi(str, Enum):
    CLOUD_TRAIL_20131101_CANCEL_QUERY = "CloudTrail_20131101.CancelQuery"

    __str__ = str.__str__


XAmzTargetAwsCloudTrailQueryApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudTrailQueryApi | str, open_enum_validator(XAmzTargetAwsCloudTrailQueryApi)
]
