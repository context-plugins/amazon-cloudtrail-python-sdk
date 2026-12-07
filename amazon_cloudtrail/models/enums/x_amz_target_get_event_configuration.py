from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEventConfiguration(str, Enum):
    CLOUD_TRAIL_20131101_GET_EVENT_CONFIGURATION = "CloudTrail_20131101.GetEventConfiguration"

    __str__ = str.__str__


XAmzTargetGetEventConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetEventConfiguration | str, open_enum_validator(XAmzTargetGetEventConfiguration)
]
