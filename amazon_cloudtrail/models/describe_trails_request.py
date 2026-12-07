from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeTrailsRequest(SdkBaseModel):
    trail_name_list: Optional[list[str]] = Field(default=UNSET, alias="trailNameList")
    """Specifies a list of trail names, trail ARNs, or both, of the trails to describe. The format of a trail ARN is:
    arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail If an empty list is specified, information for the trail in
    the current Region is returned. If an empty list is specified and IncludeShadowTrails is false, then information for
    all trails in the current Region is returned. If an empty list is specified and IncludeShadowTrails is null or true,
    then information for all trails in the current Region and any associated shadow trails in other Regions is returned.
    If one or more trail n"""

    include_shadow_trails: Optional[bool] = Field(default=UNSET, alias="includeShadowTrails")
    """Specifies whether to include shadow trails in the response. A shadow trail is the replication in a Region of a
    trail that was created in a different Region, or in the case of an organization trail, the replication of an
    organization trail in member accounts. If you do not include shadow trails, organization trails in a member account
    and Region replication trails will not be returned. The default is true."""


class DescribeTrailsRequestDict(TypedDict):
    trail_name_list: NotRequired[list[str]]
    include_shadow_trails: NotRequired[bool]
