from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryStatus(str, Enum):
    """The delivery status."""

    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    FAILED_SIGNING_FILE = "FAILED_SIGNING_FILE"
    PENDING = "PENDING"
    RESOURCE_NOT_FOUND = "RESOURCE_NOT_FOUND"
    ACCESS_DENIED = "ACCESS_DENIED"
    ACCESS_DENIED_SIGNING_FILE = "ACCESS_DENIED_SIGNING_FILE"
    CANCELLED = "CANCELLED"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


DeliveryStatusOrStr: TypeAlias = Annotated[DeliveryStatus | str, open_enum_validator(DeliveryStatus)]
