from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_tag import ResourceTag, ResourceTagDict


class ListTagsResponse(SdkBaseModel):
    resource_tag_list: Optional[list[ResourceTag]] = Field(default=UNSET, alias="ResourceTagList")
    """A list of resource tags."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Reserved for future use."""


class ListTagsResponseDict(TypedDict):
    resource_tag_list: NotRequired[list[ResourceTagDict]]
    next_token: NotRequired[str]
