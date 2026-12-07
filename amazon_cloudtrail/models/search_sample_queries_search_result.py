from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchSampleQueriesSearchResult(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a sample query."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A longer description of a sample query."""

    sql: Optional[str] = Field(default=UNSET, alias="SQL")
    """The SQL code of the sample query."""

    relevance: Optional[float] = Field(default=UNSET, alias="Relevance")
    """A value between 0 and 1 indicating the similarity between the search phrase and result."""


class SearchSampleQueriesSearchResultDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    sql: NotRequired[str]
    relevance: NotRequired[float]
