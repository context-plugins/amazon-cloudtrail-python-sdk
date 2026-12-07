from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel import Channel, ChannelDict


class ListChannelsResponse(SdkBaseModel):
    channels: Optional[list[Channel]] = Field(default=UNSET, alias="Channels")
    """The list of channels in the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next page of results after a previous API call."""


class ListChannelsResponseDict(TypedDict):
    channels: NotRequired[list[ChannelDict]]
    next_token: NotRequired[str]
