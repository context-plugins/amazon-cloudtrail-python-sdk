from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeKey(str, Enum):
    """Specifies an attribute on which to filter the events returned."""

    EVENT_ID = "EventId"
    EVENT_NAME = "EventName"
    READ_ONLY = "ReadOnly"
    USERNAME = "Username"
    RESOURCE_TYPE = "ResourceType"
    RESOURCE_NAME = "ResourceName"
    EVENT_SOURCE = "EventSource"
    ACCESS_KEY_ID = "AccessKeyId"

    __str__ = str.__str__


AttributeKeyOrStr: TypeAlias = Annotated[AttributeKey | str, open_enum_validator(AttributeKey)]
