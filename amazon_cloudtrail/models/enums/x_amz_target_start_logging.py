from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartLogging(str, Enum):
    CLOUD_TRAIL_20131101_START_LOGGING = "CloudTrail_20131101.StartLogging"

    __str__ = str.__str__


XAmzTargetStartLoggingOrStr: TypeAlias = Annotated[
    XAmzTargetStartLogging | str, open_enum_validator(XAmzTargetStartLogging)
]
