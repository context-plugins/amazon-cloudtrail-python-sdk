from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTrailsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next page of results after a previous API call. This token must be passed in with the
    same parameters that were specified in the original call. For example, if the original call specified an
    AttributeKey of 'Username' with a value of 'root', the call with NextToken should include those same parameters."""


class ListTrailsRequestDict(TypedDict):
    next_token: NotRequired[str]
