from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_sample_queries_search_result import SearchSampleQueriesSearchResult, SearchSampleQueriesSearchResultDict


class SearchSampleQueriesResponse(SdkBaseModel):
    search_results: Optional[list[SearchSampleQueriesSearchResult]] = Field(default=UNSET, alias="SearchResults")
    """A list of objects containing the search results ordered from most relevant to least relevant."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of results."""


class SearchSampleQueriesResponseDict(TypedDict):
    search_results: NotRequired[list[SearchSampleQueriesSearchResultDict]]
    next_token: NotRequired[str]
