from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict
from .tag_model import TagModel, TagModelDict


class CreateChannelResponse(SdkBaseModel):
    channel_arn: Optional[str] = Field(default=UNSET, alias="ChannelArn")
    """The Amazon Resource Name (ARN) of the new channel."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the new channel."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The partner or external event source name."""

    destinations: Optional[list[Destination]] = Field(default=UNSET, alias="Destinations")
    """The event data stores that log the events arriving through the channel."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")


class CreateChannelResponseDict(TypedDict):
    channel_arn: NotRequired[str]
    name: NotRequired[str]
    source: NotRequired[str]
    destinations: NotRequired[list[DestinationDict]]
    tags: NotRequired[list[TagModelDict]]
