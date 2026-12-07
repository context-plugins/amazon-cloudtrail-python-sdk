from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartEventDataStoreIngestion(str, Enum):
    CLOUD_TRAIL_20131101_START_EVENT_DATA_STORE_INGESTION = "CloudTrail_20131101.StartEventDataStoreIngestion"

    __str__ = str.__str__


XAmzTargetStartEventDataStoreIngestionOrStr: TypeAlias = Annotated[
    XAmzTargetStartEventDataStoreIngestion | str, open_enum_validator(XAmzTargetStartEventDataStoreIngestion)
]
