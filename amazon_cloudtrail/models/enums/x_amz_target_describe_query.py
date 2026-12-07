from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeQuery(str, Enum):
    CLOUD_TRAIL_20131101_DESCRIBE_QUERY = "CloudTrail_20131101.DescribeQuery"

    __str__ = str.__str__


XAmzTargetDescribeQueryOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeQuery | str, open_enum_validator(XAmzTargetDescribeQuery)
]
