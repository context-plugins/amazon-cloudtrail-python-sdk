from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict


class UpdateChannelResponse(SdkBaseModel):
    channel_arn: Optional[str] = Field(default=UNSET, alias="ChannelArn")
    """The ARN of the channel that was updated."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the channel that was updated."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The event source of the channel that was updated."""

    destinations: Optional[list[Destination]] = Field(default=UNSET, alias="Destinations")
    """The event data stores that log events arriving through the channel."""


class UpdateChannelResponseDict(TypedDict):
    channel_arn: NotRequired[str]
    name: NotRequired[str]
    source: NotRequired[str]
    destinations: NotRequired[list[DestinationDict]]
