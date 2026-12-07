from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryStatistics(SdkBaseModel):
    results_count: Optional[int] = Field(default=UNSET, alias="ResultsCount")
    """The number of results returned."""

    total_results_count: Optional[int] = Field(default=UNSET, alias="TotalResultsCount")
    """The total number of results returned by a query."""

    bytes_scanned: Optional[int] = Field(default=UNSET, alias="BytesScanned")
    """The total bytes that the query scanned in the event data store. This value matches the number of bytes for which
    your account is billed for the query, unless the query is still running."""


class QueryStatisticsDict(TypedDict):
    results_count: NotRequired[int]
    total_results_count: NotRequired[int]
    bytes_scanned: NotRequired[int]
