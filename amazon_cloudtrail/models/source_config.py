from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_event_selector import AdvancedEventSelector, AdvancedEventSelectorDict


class SourceConfig(SdkBaseModel):
    apply_to_all_regions: Optional[bool] = Field(default=UNSET, alias="ApplyToAllRegions")
    """Specifies whether the channel applies to a single Region or to all Regions."""

    advanced_event_selectors: Optional[list[AdvancedEventSelector]] = Field(
        default=UNSET, alias="AdvancedEventSelectors"
    )
    """The advanced event selectors that are configured for the channel."""


class SourceConfigDict(TypedDict):
    apply_to_all_regions: NotRequired[bool]
    advanced_event_selectors: NotRequired[list[AdvancedEventSelectorDict]]
