from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableFederation(str, Enum):
    CLOUD_TRAIL_20131101_DISABLE_FEDERATION = "CloudTrail_20131101.DisableFederation"

    __str__ = str.__str__


XAmzTargetDisableFederationOrStr: TypeAlias = Annotated[
    XAmzTargetDisableFederation | str, open_enum_validator(XAmzTargetDisableFederation)
]
