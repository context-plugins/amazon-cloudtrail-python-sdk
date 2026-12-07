from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaxEventSize(str, Enum):
    """The maximum allowed size for events stored in the specified event data store."""

    STANDARD = "Standard"
    LARGE = "Large"

    __str__ = str.__str__


MaxEventSizeOrStr: TypeAlias = Annotated[MaxEventSize | str, open_enum_validator(MaxEventSize)]
