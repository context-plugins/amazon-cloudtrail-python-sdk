from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class RemoveTagsRequest(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """Specifies the ARN of the trail, event data store, dashboard, or channel from which tags should be removed.
    Example trail ARN format: arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail Example event data store ARN
    format: arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE Example
    dashboard ARN format: arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash Example channel ARN format:
    arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890"""

    tags_list: list[TagModel] = Field(alias="TagsList")
    """Specifies a list of tags to be removed."""


class RemoveTagsRequestDict(TypedDict):
    resource_id: str
    tags_list: list[TagModelDict]
