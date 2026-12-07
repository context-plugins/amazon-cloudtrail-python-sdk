from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEventDataStores(str, Enum):
    CLOUD_TRAIL_20131101_LIST_EVENT_DATA_STORES = "CloudTrail_20131101.ListEventDataStores"

    __str__ = str.__str__


XAmzTargetListEventDataStoresOrStr: TypeAlias = Annotated[
    XAmzTargetListEventDataStores | str, open_enum_validator(XAmzTargetListEventDataStores)
]
