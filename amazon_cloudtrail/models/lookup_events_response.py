from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict


class LookupEventsResponse(SdkBaseModel):
    events: Optional[list[Event]] = Field(default=UNSET, alias="Events")
    """A list of events returned based on the lookup attributes specified and the CloudTrail event. The events list is
    sorted by time. The most recent event is listed first."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next page of results after a previous API call. If the token does not appear, there
    are no more results to return. The token must be passed in with the same parameters as the previous call. For
    example, if the original call specified an AttributeKey of 'Username' with a value of 'root', the call with
    NextToken should include those same parameters."""


class LookupEventsResponseDict(TypedDict):
    events: NotRequired[list[EventDict]]
    next_token: NotRequired[str]
