from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableFederation(str, Enum):
    CLOUD_TRAIL_20131101_ENABLE_FEDERATION = "CloudTrail_20131101.EnableFederation"

    __str__ = str.__str__


XAmzTargetEnableFederationOrStr: TypeAlias = Annotated[
    XAmzTargetEnableFederation | str, open_enum_validator(XAmzTargetEnableFederation)
]
