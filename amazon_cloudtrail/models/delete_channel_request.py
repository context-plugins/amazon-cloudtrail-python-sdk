from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteChannelRequest(SdkBaseModel):
    channel: str = Field(alias="Channel")
    """The ARN or the UUID value of the channel that you want to delete."""


class DeleteChannelRequestDict(TypedDict):
    channel: str
