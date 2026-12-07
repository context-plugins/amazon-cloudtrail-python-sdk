from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRestoreEventDataStoreResponse(str, Enum):
    """The status of the event data store."""

    CREATED = "CREATED"
    ENABLED = "ENABLED"
    PENDING_DELETION = "PENDING_DELETION"
    STARTING_INGESTION = "STARTING_INGESTION"
    STOPPING_INGESTION = "STOPPING_INGESTION"
    STOPPED_INGESTION = "STOPPED_INGESTION"

    __str__ = str.__str__


StatusRestoreEventDataStoreResponseOrStr: TypeAlias = Annotated[
    StatusRestoreEventDataStoreResponse | str, open_enum_validator(StatusRestoreEventDataStoreResponse)
]
