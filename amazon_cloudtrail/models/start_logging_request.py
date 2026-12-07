from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartLoggingRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """Specifies the name or the CloudTrail ARN of the trail for which CloudTrail logs Amazon Web Services API calls.
    The following is the format of a trail ARN. arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail"""


class StartLoggingRequestDict(TypedDict):
    name: str
