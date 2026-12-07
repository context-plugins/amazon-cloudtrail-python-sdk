from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopEventDataStoreIngestion(str, Enum):
    CLOUD_TRAIL_20131101_STOP_EVENT_DATA_STORE_INGESTION = "CloudTrail_20131101.StopEventDataStoreIngestion"

    __str__ = str.__str__


XAmzTargetStopEventDataStoreIngestionOrStr: TypeAlias = Annotated[
    XAmzTargetStopEventDataStoreIngestion | str, open_enum_validator(XAmzTargetStopEventDataStoreIngestion)
]
