from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutEventConfiguration(str, Enum):
    CLOUD_TRAIL_20131101_PUT_EVENT_CONFIGURATION = "CloudTrail_20131101.PutEventConfiguration"

    __str__ = str.__str__


XAmzTargetPutEventConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutEventConfiguration | str, open_enum_validator(XAmzTargetPutEventConfiguration)
]
