from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetResourcePolicy(str, Enum):
    CLOUD_TRAIL_20131101_GET_RESOURCE_POLICY = "CloudTrail_20131101.GetResourcePolicy"

    __str__ = str.__str__


XAmzTargetGetResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetResourcePolicy | str, open_enum_validator(XAmzTargetGetResourcePolicy)
]
