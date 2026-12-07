from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEventDataStore(str, Enum):
    CLOUD_TRAIL_20131101_GET_EVENT_DATA_STORE = "CloudTrail_20131101.GetEventDataStore"

    __str__ = str.__str__


XAmzTargetGetEventDataStoreOrStr: TypeAlias = Annotated[
    XAmzTargetGetEventDataStore | str, open_enum_validator(XAmzTargetGetEventDataStore)
]
