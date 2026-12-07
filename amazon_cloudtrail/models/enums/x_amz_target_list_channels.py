from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListChannels(str, Enum):
    CLOUD_TRAIL_20131101_LIST_CHANNELS = "CloudTrail_20131101.ListChannels"

    __str__ = str.__str__


XAmzTargetListChannelsOrStr: TypeAlias = Annotated[
    XAmzTargetListChannels | str, open_enum_validator(XAmzTargetListChannels)
]
