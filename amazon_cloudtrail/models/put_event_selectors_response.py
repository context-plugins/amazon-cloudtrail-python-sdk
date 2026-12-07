from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_event_selector import AdvancedEventSelector, AdvancedEventSelectorDict
from .event_selector import EventSelector, EventSelectorDict


class PutEventSelectorsResponse(SdkBaseModel):
    trail_arn: Optional[str] = Field(default=UNSET, alias="TrailARN")
    """Specifies the ARN of the trail that was updated with event selectors. The following is the format of a trail ARN.
    arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail"""

    event_selectors: Optional[list[EventSelector]] = Field(default=UNSET, alias="EventSelectors")
    """Specifies the event selectors configured for your trail."""

    advanced_event_selectors: Optional[list[AdvancedEventSelector]] = Field(
        default=UNSET, alias="AdvancedEventSelectors"
    )
    """Specifies the advanced event selectors configured for your trail."""


class PutEventSelectorsResponseDict(TypedDict):
    trail_arn: NotRequired[str]
    event_selectors: NotRequired[list[EventSelectorDict]]
    advanced_event_selectors: NotRequired[list[AdvancedEventSelectorDict]]
