from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateEventDataStore(str, Enum):
    CLOUD_TRAIL_20131101_UPDATE_EVENT_DATA_STORE = "CloudTrail_20131101.UpdateEventDataStore"

    __str__ = str.__str__


XAmzTargetUpdateEventDataStoreOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateEventDataStore | str, open_enum_validator(XAmzTargetUpdateEventDataStore)
]
