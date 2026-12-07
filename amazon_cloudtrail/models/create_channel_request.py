from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict
from .tag_model import TagModel, TagModelDict


class CreateChannelRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the channel."""

    source: str = Field(alias="Source")
    """The name of the partner or external event source. You cannot change this name after you create the channel. A
    maximum of one channel is allowed per source. A source can be either Custom for all valid non-Amazon Web Services
    events, or the name of a partner event source. For information about the source names for available partners, see
    Additional information about integration partners in the CloudTrail User Guide."""

    destinations: list[Destination] = Field(alias="Destinations")
    """One or more event data stores to which events arriving through a channel will be logged."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")


class CreateChannelRequestDict(TypedDict):
    name: str
    source: str
    destinations: list[DestinationDict]
    tags: NotRequired[list[TagModelDict]]
