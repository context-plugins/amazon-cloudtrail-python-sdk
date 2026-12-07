from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetChannel(str, Enum):
    CLOUD_TRAIL_20131101_GET_CHANNEL = "CloudTrail_20131101.GetChannel"

    __str__ = str.__str__


XAmzTargetGetChannelOrStr: TypeAlias = Annotated[XAmzTargetGetChannel | str, open_enum_validator(XAmzTargetGetChannel)]
