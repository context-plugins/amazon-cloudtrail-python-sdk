from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """Specifies whether the refresh schedule is enabled. Set the value to ENABLED to enable the refresh schedule, or to
    DISABLED to turn off the refresh schedule."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
