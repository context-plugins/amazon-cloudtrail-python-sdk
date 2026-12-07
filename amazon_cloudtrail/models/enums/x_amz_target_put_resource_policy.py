from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutResourcePolicy(str, Enum):
    CLOUD_TRAIL_20131101_PUT_RESOURCE_POLICY = "CloudTrail_20131101.PutResourcePolicy"

    __str__ = str.__str__


XAmzTargetPutResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutResourcePolicy | str, open_enum_validator(XAmzTargetPutResourcePolicy)
]
