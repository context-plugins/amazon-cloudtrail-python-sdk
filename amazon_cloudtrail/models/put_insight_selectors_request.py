from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insight_selector import InsightSelector, InsightSelectorDict


class PutInsightSelectorsRequest(SdkBaseModel):
    trail_name: Optional[str] = Field(default=UNSET, alias="TrailName")
    """The name of the CloudTrail trail for which you want to change or add Insights selectors. You cannot use this
    parameter with the EventDataStore and InsightsDestination parameters."""

    insight_selectors: list[InsightSelector] = Field(alias="InsightSelectors")
    """Contains the Insights types you want to log on a specific category of events on a trail or event data store.
    ApiCallRateInsight and ApiErrorRateInsight are valid Insight types.The EventCategory field can specify Management or
    Data events or both. For event data store, you can log Insights for management events only. The ApiCallRateInsight
    Insights type analyzes write-only management API calls or read and write data API calls that are aggregated per
    minute against a baseline API call volume. The ApiErrorRateInsight Insights type analyzes management and data API
    calls that result in error codes."""

    event_data_store: Optional[str] = Field(default=UNSET, alias="EventDataStore")
    """The ARN (or ID suffix of the ARN) of the source event data store for which you want to change or add Insights
    selectors. To enable Insights on an event data store, you must provide both the EventDataStore and
    InsightsDestination parameters. You cannot use this parameter with the TrailName parameter."""

    insights_destination: Optional[str] = Field(default=UNSET, alias="InsightsDestination")
    """The ARN (or ID suffix of the ARN) of the destination event data store that logs Insights events. To enable
    Insights on an event data store, you must provide both the EventDataStore and InsightsDestination parameters. You
    cannot use this parameter with the TrailName parameter."""


class PutInsightSelectorsRequestDict(TypedDict):
    trail_name: NotRequired[str]
    insight_selectors: list[InsightSelectorDict]
    event_data_store: NotRequired[str]
    insights_destination: NotRequired[str]
