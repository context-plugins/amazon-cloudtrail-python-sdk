from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetChannelRequest(SdkBaseModel):
    channel: str = Field(alias="Channel")
    """The ARN or UUID of a channel."""


class GetChannelRequestDict(TypedDict):
    channel: str
