from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_event_selector import AdvancedEventSelector, AdvancedEventSelectorDict
from .event_selector import EventSelector, EventSelectorDict


class PutEventSelectorsRequest(SdkBaseModel):
    trail_name: str = Field(alias="TrailName")
    """Specifies the name of the trail or trail ARN. If you specify a trail name, the string must meet the following
    requirements: Contain only ASCII letters (a-z, A-Z), numbers (0-9), periods (.), underscores (_), or dashes (-)
    Start with a letter or number, and end with a letter or number Be between 3 and 128 characters Have no adjacent
    periods, underscores or dashes. Names like my-_namespace and my--namespace are not valid. Not be in IP address
    format (for example, 192.168.5.4) If you specify a trail ARN, it must be in the following format.
    arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail"""

    event_selectors: Optional[list[EventSelector]] = Field(default=UNSET, alias="EventSelectors")
    """Specifies the settings for your event selectors. You can use event selectors to log management events and data
    events for the following resource types: AWS::DynamoDB::Table AWS::Lambda::Function AWS::S3::Object You can't use
    event selectors to log network activity events. You can configure up to five event selectors for a trail. You can
    use either EventSelectors or AdvancedEventSelectors in a PutEventSelectors request, but not both. If you apply
    EventSelectors to a trail, any existing AdvancedEventSelectors are overwritten."""

    advanced_event_selectors: Optional[list[AdvancedEventSelector]] = Field(
        default=UNSET, alias="AdvancedEventSelectors"
    )
    """Specifies the settings for advanced event selectors. You can use advanced event selectors to log management
    events, data events for all resource types, and network activity events. You can add advanced event selectors, and
    conditions for your advanced event selectors, up to a maximum of 500 values for all conditions and selectors on a
    trail. You can use either AdvancedEventSelectors or EventSelectors, but not both. If you apply
    AdvancedEventSelectors to a trail, any existing EventSelectors are overwritten. For more information about advanced
    event selectors, see Logging data events and Logging"""


class PutEventSelectorsRequestDict(TypedDict):
    trail_name: str
    event_selectors: NotRequired[list[EventSelectorDict]]
    advanced_event_selectors: NotRequired[list[AdvancedEventSelectorDict]]
