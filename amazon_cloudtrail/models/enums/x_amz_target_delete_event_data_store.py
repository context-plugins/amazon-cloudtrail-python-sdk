from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteEventDataStore(str, Enum):
    CLOUD_TRAIL_20131101_DELETE_EVENT_DATA_STORE = "CloudTrail_20131101.DeleteEventDataStore"

    __str__ = str.__str__


XAmzTargetDeleteEventDataStoreOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteEventDataStore | str, open_enum_validator(XAmzTargetDeleteEventDataStore)
]
