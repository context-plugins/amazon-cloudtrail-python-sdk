from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopLoggingRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """Specifies the name or the CloudTrail ARN of the trail for which CloudTrail will stop logging Amazon Web Services
    API calls. The following is the format of a trail ARN. arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail"""


class StopLoggingRequestDict(TypedDict):
    name: str
