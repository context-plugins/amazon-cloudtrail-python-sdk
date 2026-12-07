from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query import Query, QueryDict


class ListQueriesResponse(SdkBaseModel):
    queries: Optional[list[Query]] = Field(default=UNSET, alias="Queries")
    """Lists matching query results, and shows query ID, status, and creation time of each query."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of results."""


class ListQueriesResponseDict(TypedDict):
    queries: NotRequired[list[QueryDict]]
    next_token: NotRequired[str]
