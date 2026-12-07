from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTrails(str, Enum):
    CLOUD_TRAIL_20131101_DESCRIBE_TRAILS = "CloudTrail_20131101.DescribeTrails"

    __str__ = str.__str__


XAmzTargetDescribeTrailsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTrails | str, open_enum_validator(XAmzTargetDescribeTrails)
]
