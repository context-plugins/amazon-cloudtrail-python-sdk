from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutResourcePolicyResponse(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the CloudTrail event data store, dashboard, or channel attached to the
    resource-based policy. Example event data store ARN format:
    arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE Example dashboard ARN
    format: arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash Example channel ARN format:
    arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890"""

    resource_policy: Optional[str] = Field(default=UNSET, alias="ResourcePolicy")
    """The JSON-formatted string of the Amazon Web Services resource-based policy attached to the CloudTrail event data
    store, dashboard, or channel."""

    delegated_admin_resource_policy: Optional[str] = Field(default=UNSET, alias="DelegatedAdminResourcePolicy")
    """The default resource-based policy that is automatically generated for the delegated administrator of an
    Organizations organization. This policy will be evaluated in tandem with any policy you submit for the resource. For
    more information about this policy, see Default resource policy for delegated administrators."""


class PutResourcePolicyResponseDict(TypedDict):
    resource_arn: NotRequired[str]
    resource_policy: NotRequired[str]
    delegated_admin_resource_policy: NotRequired[str]
