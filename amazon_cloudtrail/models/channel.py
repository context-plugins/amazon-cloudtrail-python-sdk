from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Channel(SdkBaseModel):
    channel_arn: Optional[str] = Field(default=UNSET, alias="ChannelArn")
    """The Amazon Resource Name (ARN) of a channel."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the CloudTrail channel. For service-linked channels, the name is
    aws-service-channel/service-name/custom-suffix where service-name represents the name of the Amazon Web Services
    service that created the channel and custom-suffix represents the suffix created by the Amazon Web Services
    service."""


class ChannelDict(TypedDict):
    channel_arn: NotRequired[str]
    name: NotRequired[str]
