from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource import Resource, ResourceDict


class Event(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="EventId")
    """The CloudTrail ID of the event returned."""

    event_name: Optional[str] = Field(default=UNSET, alias="EventName")
    """The name of the event returned."""

    read_only: Optional[str] = Field(default=UNSET, alias="ReadOnly")
    """Information about whether the event is a write event or a read event."""

    access_key_id: Optional[str] = Field(default=UNSET, alias="AccessKeyId")
    """The Amazon Web Services access key ID that was used to sign the request. If the request was made with temporary
    security credentials, this is the access key ID of the temporary credentials."""

    event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventTime")
    """The date and time of the event returned."""

    event_source: Optional[str] = Field(default=UNSET, alias="EventSource")
    """The Amazon Web Services service to which the request was made."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """A user name or role name of the requester that called the API in the event returned."""

    resources: Optional[list[Resource]] = Field(default=UNSET, alias="Resources")
    """A list of resources referenced by the event returned."""

    cloud_trail_event: Optional[str] = Field(default=UNSET, alias="CloudTrailEvent")
    """A JSON string that contains a representation of the event returned."""


class EventDict(TypedDict):
    event_id: NotRequired[str]
    event_name: NotRequired[str]
    read_only: NotRequired[str]
    access_key_id: NotRequired[str]
    event_time: NotRequired[RFC3339DateTime]
    event_source: NotRequired[str]
    username: NotRequired[str]
    resources: NotRequired[list[ResourceDict]]
    cloud_trail_event: NotRequired[str]
