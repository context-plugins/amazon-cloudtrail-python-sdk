from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of destination for events arriving from a channel. For channels used for a CloudTrail Lake integration,
    the value is EVENT_DATA_STORE. For service-linked channels, the value is AWS_SERVICE."""

    EVENT_DATA_STORE = "EVENT_DATA_STORE"
    AWS_SERVICE = "AWS_SERVICE"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
