from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutResourcePolicyRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the CloudTrail event data store, dashboard, or channel attached to the
    resource-based policy. Example event data store ARN format:
    arn:aws:cloudtrail:us-east-2:123456789012:eventdatastore/EXAMPLE-f852-4e8f-8bd1-bcf6cEXAMPLE Example dashboard ARN
    format: arn:aws:cloudtrail:us-east-1:123456789012:dashboard/exampleDash Example channel ARN format:
    arn:aws:cloudtrail:us-east-2:123456789012:channel/01234567890"""

    resource_policy: str = Field(alias="ResourcePolicy")
    """A JSON-formatted string for an Amazon Web Services resource-based policy. For example resource-based policies,
    see CloudTrail resource-based policy examples in the CloudTrail User Guide."""


class PutResourcePolicyRequestDict(TypedDict):
    resource_arn: str
    resource_policy: str
