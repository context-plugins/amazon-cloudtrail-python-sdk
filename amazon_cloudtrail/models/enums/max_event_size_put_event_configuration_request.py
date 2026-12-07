from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaxEventSizePutEventConfigurationRequest(str, Enum):
    """The maximum allowed size for events to be stored in the specified event data store. If you are using context key
    selectors, MaxEventSize must be set to Large."""

    STANDARD = "Standard"
    LARGE = "Large"

    __str__ = str.__str__


MaxEventSizePutEventConfigurationRequestOrStr: TypeAlias = Annotated[
    MaxEventSizePutEventConfigurationRequest | str, open_enum_validator(MaxEventSizePutEventConfigurationRequest)
]
