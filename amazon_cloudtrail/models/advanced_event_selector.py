from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_field_selector import AdvancedFieldSelector, AdvancedFieldSelectorDict


class AdvancedEventSelector(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """An optional, descriptive name for an advanced event selector, such as "Log data events for only two S3
    buckets"."""

    field_selectors: list[AdvancedFieldSelector] = Field(alias="FieldSelectors")
    """Contains all selector statements in an advanced event selector."""


class AdvancedEventSelectorDict(TypedDict):
    name: NotRequired[str]
    field_selectors: list[AdvancedFieldSelectorDict]
