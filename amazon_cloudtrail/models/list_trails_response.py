from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trail_info import TrailInfo, TrailInfoDict


class ListTrailsResponse(SdkBaseModel):
    trails: Optional[list[TrailInfo]] = Field(default=UNSET, alias="Trails")
    """Returns the name, ARN, and home Region of trails in the current account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next page of results after a previous API call. If the token does not appear, there
    are no more results to return. The token must be passed in with the same parameters as the previous call. For
    example, if the original call specified an AttributeKey of 'Username' with a value of 'root', the call with
    NextToken should include those same parameters."""


class ListTrailsResponseDict(TypedDict):
    trails: NotRequired[list[TrailInfoDict]]
    next_token: NotRequired[str]
