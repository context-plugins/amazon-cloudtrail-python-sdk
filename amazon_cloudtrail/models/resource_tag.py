from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ResourceTag(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """Specifies the ARN of the resource."""

    tags_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagsList")
    """A list of tags."""


class ResourceTagDict(TypedDict):
    resource_id: NotRequired[str]
    tags_list: NotRequired[list[TagModelDict]]
