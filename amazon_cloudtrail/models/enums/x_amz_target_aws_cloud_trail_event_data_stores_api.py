from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudTrailEventDataStoresApi(str, Enum):
    CLOUD_TRAIL_20131101_CREATE_EVENT_DATA_STORE = "CloudTrail_20131101.CreateEventDataStore"

    __str__ = str.__str__


XAmzTargetAwsCloudTrailEventDataStoresApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudTrailEventDataStoresApi | str, open_enum_validator(XAmzTargetAwsCloudTrailEventDataStoresApi)
]
