from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloudTrailEventDataStoresApi(str, Enum):
    """The status of event data store creation."""

    CREATED = "CREATED"
    ENABLED = "ENABLED"
    PENDING_DELETION = "PENDING_DELETION"
    STARTING_INGESTION = "STARTING_INGESTION"
    STOPPING_INGESTION = "STOPPING_INGESTION"
    STOPPED_INGESTION = "STOPPED_INGESTION"

    __str__ = str.__str__


StatusAwsCloudTrailEventDataStoresApiOrStr: TypeAlias = Annotated[
    StatusAwsCloudTrailEventDataStoresApi | str, open_enum_validator(StatusAwsCloudTrailEventDataStoresApi)
]
