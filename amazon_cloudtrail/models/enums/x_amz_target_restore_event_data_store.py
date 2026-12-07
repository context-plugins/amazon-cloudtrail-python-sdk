from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRestoreEventDataStore(str, Enum):
    CLOUD_TRAIL_20131101_RESTORE_EVENT_DATA_STORE = "CloudTrail_20131101.RestoreEventDataStore"

    __str__ = str.__str__


XAmzTargetRestoreEventDataStoreOrStr: TypeAlias = Annotated[
    XAmzTargetRestoreEventDataStore | str, open_enum_validator(XAmzTargetRestoreEventDataStore)
]
