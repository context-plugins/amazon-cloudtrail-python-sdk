from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListPublicKeysRequest(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Optionally specifies, in UTC, the start of the time range to look up public keys for CloudTrail digest files. If
    not specified, the current time is used, and the current public key is returned."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """Optionally specifies, in UTC, the end of the time range to look up public keys for CloudTrail digest files. If
    not specified, the current time is used."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Reserved for future use."""


class ListPublicKeysRequestDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    next_token: NotRequired[str]
