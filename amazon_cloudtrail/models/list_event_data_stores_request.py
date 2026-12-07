from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListEventDataStoresRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of event data store results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of event data stores to display on a single page."""


class ListEventDataStoresRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
