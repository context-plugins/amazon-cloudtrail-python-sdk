from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantRnmrbt(str, Enum):
    """The status of an event data store."""

    CREATED = "CREATED"
    ENABLED = "ENABLED"
    PENDING_DELETION = "PENDING_DELETION"
    STARTING_INGESTION = "STARTING_INGESTION"
    STOPPING_INGESTION = "STOPPING_INGESTION"
    STOPPED_INGESTION = "STOPPED_INGESTION"

    __str__ = str.__str__


StatusVariantRnmrbtOrStr: TypeAlias = Annotated[StatusVariantRnmrbt | str, open_enum_validator(StatusVariantRnmrbt)]
