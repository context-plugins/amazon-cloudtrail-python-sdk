from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.event_category_lookup_events_request import EventCategoryLookupEventsRequestOrStr
from .lookup_attribute import LookupAttribute, LookupAttributeDict


class LookupEventsRequestAwsCloudTrailOperationsApi(SdkBaseModel):
    lookup_attributes: Optional[list[LookupAttribute]] = Field(default=UNSET, alias="LookupAttributes")
    """Contains a list of lookup attributes. Currently the list can contain only one item."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Specifies that only events that occur after or at the specified time are returned. If the specified start time is
    after the specified end time, an error is returned."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """Specifies that only events that occur before or at the specified time are returned. If the specified end time is
    before the specified start time, an error is returned."""

    event_category: Optional[EventCategoryLookupEventsRequestOrStr] = Field(default=UNSET, alias="EventCategory")
    """Specifies the event category. If you do not specify an event category, events of the category are not returned in
    the response. For example, if you do not specify insight as the value of EventCategory, no Insights events are
    returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The number of events to return. Possible values are 1 through 50. The default is 50."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next page of results after a previous API call. This token must be passed in with the
    same parameters that were specified in the original call. For example, if the original call specified an
    AttributeKey of 'Username' with a value of 'root', the call with NextToken should include those same parameters."""


class LookupEventsRequestAwsCloudTrailOperationsApiDict(TypedDict):
    lookup_attributes: NotRequired[list[LookupAttributeDict]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    event_category: NotRequired[EventCategoryLookupEventsRequestOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
