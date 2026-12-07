from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsRequest(SdkBaseModel):
    resource_id_list: list[str] = Field(alias="ResourceIdList")
    """Specifies a list of trail, event data store, dashboard, or channel ARNs whose tags will be listed. The list has a
    limit of 20 ARNs. Example trail ARN format: arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail Example event
    data store ARN format: arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE
    Example dashboard ARN format: arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash Example channel ARN
    format: arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Reserved for future use."""


class ListTagsRequestDict(TypedDict):
    resource_id_list: list[str]
    next_token: NotRequired[str]
