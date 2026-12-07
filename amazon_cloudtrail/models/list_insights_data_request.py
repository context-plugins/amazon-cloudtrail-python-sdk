from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListInsightsDataRequest(SdkBaseModel):
    insight_source: str = Field(alias="InsightSource")
    """The Amazon Resource Name(ARN) of the trail for which you want to retrieve Insights events."""

    data_type: Literal["InsightsEvents"] = Field(default="InsightsEvents", alias="DataType")
    """Specifies the category of events returned. To fetch Insights events, specify InsightsEvents as the value of
    DataType"""

    dimensions: Optional[dict[str, str]] = Field(default=UNSET, alias="Dimensions")
    """Contains a map of dimensions. Currently the map can contain only one item."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Specifies that only events that occur after or at the specified time are returned. If the specified start time is
    after the specified end time, an error is returned."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """Specifies that only events that occur before or at the specified time are returned. If the specified end time is
    before the specified start time, an error is returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The number of events to return. Possible values are 1 through 50. The default is 50."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next page of results after a previous API call. This token must be passed in with the
    same parameters that were specified in the original call. For example, if the original call specified a EventName as
    a dimension with PutObject as a value, the call with NextToken should include those same parameters."""


class ListInsightsDataRequestDict(TypedDict):
    insight_source: str
    data_type: Literal["InsightsEvents"]
    dimensions: NotRequired[dict[str, str]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
