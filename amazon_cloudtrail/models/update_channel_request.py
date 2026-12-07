from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict


class UpdateChannelRequest(SdkBaseModel):
    channel: str = Field(alias="Channel")
    """The ARN or ID (the ARN suffix) of the channel that you want to update."""

    destinations: Optional[list[Destination]] = Field(default=UNSET, alias="Destinations")
    """The ARNs of event data stores that you want to log events arriving through the channel."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Changes the name of the channel."""


class UpdateChannelRequestDict(TypedDict):
    channel: str
    destinations: NotRequired[list[DestinationDict]]
    name: NotRequired[str]
