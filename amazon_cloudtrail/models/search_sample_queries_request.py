from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchSampleQueriesRequest(SdkBaseModel):
    search_phrase: str = Field(alias="SearchPhrase")
    """The natural language phrase to use for the semantic search. The phrase must be in English. The length constraint
    is in characters, not words."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return on a single page. The default value is 10."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of results. The length constraint is in characters, not words."""


class SearchSampleQueriesRequestDict(TypedDict):
    search_phrase: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
