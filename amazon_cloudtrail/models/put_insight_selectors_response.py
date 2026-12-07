from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insight_selector import InsightSelector, InsightSelectorDict


class PutInsightSelectorsResponse(SdkBaseModel):
    trail_arn: Optional[str] = Field(default=UNSET, alias="TrailARN")
    """The Amazon Resource Name (ARN) of a trail for which you want to change or add Insights selectors."""

    insight_selectors: Optional[list[InsightSelector]] = Field(default=UNSET, alias="InsightSelectors")
    """Contains the Insights types you want to log on a specific category of events in a trail or event data store.
    ApiCallRateInsight and ApiErrorRateInsight are valid Insight types.The EventCategory field can specify Management or
    Data events or both. For event data store, you can only log Insights for management events only."""

    event_data_store_arn: Optional[str] = Field(default=UNSET, alias="EventDataStoreArn")
    """The Amazon Resource Name (ARN) of the source event data store for which you want to change or add Insights
    selectors."""

    insights_destination: Optional[str] = Field(default=UNSET, alias="InsightsDestination")
    """The ARN of the destination event data store that logs Insights events."""


class PutInsightSelectorsResponseDict(TypedDict):
    trail_arn: NotRequired[str]
    insight_selectors: NotRequired[list[InsightSelectorDict]]
    event_data_store_arn: NotRequired[str]
    insights_destination: NotRequired[str]
