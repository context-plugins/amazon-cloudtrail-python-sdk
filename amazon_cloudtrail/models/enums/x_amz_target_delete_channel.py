from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteChannel(str, Enum):
    CLOUD_TRAIL_20131101_DELETE_CHANNEL = "CloudTrail_20131101.DeleteChannel"

    __str__ = str.__str__


XAmzTargetDeleteChannelOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteChannel | str, open_enum_validator(XAmzTargetDeleteChannel)
]
