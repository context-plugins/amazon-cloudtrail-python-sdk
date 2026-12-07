from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type import TypeOrStr


class Destination(SdkBaseModel):
    type_: TypeOrStr = Field(alias="Type")
    """The type of destination for events arriving from a channel. For channels used for a CloudTrail Lake integration,
    the value is EVENT_DATA_STORE. For service-linked channels, the value is AWS_SERVICE."""

    location: str = Field(alias="Location")
    """For channels used for a CloudTrail Lake integration, the location is the ARN of an event data store that receives
    events from a channel. For service-linked channels, the location is the name of the Amazon Web Services service."""


class DestinationDict(TypedDict):
    type_: TypeOrStr
    location: str
