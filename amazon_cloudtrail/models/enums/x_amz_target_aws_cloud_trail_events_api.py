from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudTrailEventsApi(str, Enum):
    CLOUD_TRAIL_20131101_LOOKUP_EVENTS = "CloudTrail_20131101.LookupEvents"

    __str__ = str.__str__


XAmzTargetAwsCloudTrailEventsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudTrailEventsApi | str, open_enum_validator(XAmzTargetAwsCloudTrailEventsApi)
]
