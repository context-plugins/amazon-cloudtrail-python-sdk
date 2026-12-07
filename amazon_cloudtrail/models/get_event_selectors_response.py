from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_event_selector import AdvancedEventSelector, AdvancedEventSelectorDict
from .event_selector import EventSelector, EventSelectorDict


class GetEventSelectorsResponse(SdkBaseModel):
    trail_arn: Optional[str] = Field(default=UNSET, alias="TrailARN")
    """The specified trail ARN that has the event selectors."""

    event_selectors: Optional[list[EventSelector]] = Field(default=UNSET, alias="EventSelectors")
    """The event selectors that are configured for the trail."""

    advanced_event_selectors: Optional[list[AdvancedEventSelector]] = Field(
        default=UNSET, alias="AdvancedEventSelectors"
    )
    """The advanced event selectors that are configured for the trail."""


class GetEventSelectorsResponseDict(TypedDict):
    trail_arn: NotRequired[str]
    event_selectors: NotRequired[list[EventSelectorDict]]
    advanced_event_selectors: NotRequired[list[AdvancedEventSelectorDict]]
