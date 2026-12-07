from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key in a key-value pair. The key must be must be no longer than 128 Unicode characters. The key must be
    unique for the resource to which it applies."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value in a key-value pair of a tag. The value must be no longer than 256 Unicode characters."""


class TagModelDict(TypedDict):
    key: str
    value: NotRequired[str]
