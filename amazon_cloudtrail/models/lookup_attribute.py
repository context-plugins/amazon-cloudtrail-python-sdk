from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.attribute_key import AttributeKeyOrStr


class LookupAttribute(SdkBaseModel):
    attribute_key: AttributeKeyOrStr = Field(alias="AttributeKey")
    """Specifies an attribute on which to filter the events returned."""

    attribute_value: str = Field(alias="AttributeValue")
    r"""Specifies a value for the specified AttributeKey. The maximum length for the AttributeValue is 2000 characters.
    The following characters ('_', ' ', ',', '\\n') count as two characters towards the 2000 character limit."""


class LookupAttributeDict(TypedDict):
    attribute_key: AttributeKeyOrStr
    attribute_value: str
