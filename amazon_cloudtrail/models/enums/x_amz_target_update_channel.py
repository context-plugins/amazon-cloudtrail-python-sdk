from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateChannel(str, Enum):
    CLOUD_TRAIL_20131101_UPDATE_CHANNEL = "CloudTrail_20131101.UpdateChannel"

    __str__ = str.__str__


XAmzTargetUpdateChannelOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateChannel | str, open_enum_validator(XAmzTargetUpdateChannel)
]
