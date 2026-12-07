from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_aws_cloud_trail_operations_api import TypeAwsCloudTrailOperationsApiOrStr


class ContextKeySelector(SdkBaseModel):
    type_: TypeAwsCloudTrailOperationsApiOrStr = Field(alias="Type")
    """Specifies the type of the event record field in ContextKeySelector. Valid values include RequestContext,
    TagContext."""

    equals: list[str] = Field(alias="Equals")
    """A list of keys defined by Type to be included in CloudTrail enriched events."""


class ContextKeySelectorDict(TypedDict):
    type_: TypeAwsCloudTrailOperationsApiOrStr
    equals: list[str]
