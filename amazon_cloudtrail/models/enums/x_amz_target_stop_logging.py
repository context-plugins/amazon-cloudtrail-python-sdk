from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopLogging(str, Enum):
    CLOUD_TRAIL_20131101_STOP_LOGGING = "CloudTrail_20131101.StopLogging"

    __str__ = str.__str__


XAmzTargetStopLoggingOrStr: TypeAlias = Annotated[
    XAmzTargetStopLogging | str, open_enum_validator(XAmzTargetStopLogging)
]
