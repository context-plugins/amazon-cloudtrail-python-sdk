from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FederationStatus(str, Enum):
    """Indicates the Lake query federation status. The status is ENABLED if Lake query federation is enabled, or
    DISABLED if Lake query federation is disabled. You cannot delete an event data store if the FederationStatus is
    ENABLED."""

    ENABLING = "ENABLING"
    ENABLED = "ENABLED"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"

    __str__ = str.__str__


FederationStatusOrStr: TypeAlias = Annotated[FederationStatus | str, open_enum_validator(FederationStatus)]
