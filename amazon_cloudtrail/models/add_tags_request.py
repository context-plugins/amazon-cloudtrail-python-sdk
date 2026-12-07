from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsRequest(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """Specifies the ARN of the trail, event data store, dashboard, or channel to which one or more tags will be added.
    The format of a trail ARN is: arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail The format of an event data
    store ARN is: arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE The
    format of a dashboard ARN is: arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash The format of a
    channel ARN is: arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890"""

    tags_list: list[TagModel] = Field(alias="TagsList")
    """Contains a list of tags, up to a limit of 50"""


class AddTagsRequestDict(TypedDict):
    resource_id: str
    tags_list: list[TagModelDict]
