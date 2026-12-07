from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_category_aws_cloud_trail_operations_api import EventCategoryAwsCloudTrailOperationsApiOrStr
from .enums.insight_type import InsightTypeOrStr


class InsightSelector(SdkBaseModel):
    insight_type: Optional[InsightTypeOrStr] = Field(default=UNSET, alias="InsightType")
    """The type of Insights events to log on a trail or event data store. ApiCallRateInsight and ApiErrorRateInsight are
    valid Insight types. The ApiCallRateInsight Insights type analyzes write-only management API calls or read and write
    data API calls that are aggregated per minute against a baseline API call volume. The ApiErrorRateInsight Insights
    type analyzes management and data API calls that result in error codes. The error is shown if the API call is
    unsuccessful."""

    event_categories: Optional[list[EventCategoryAwsCloudTrailOperationsApiOrStr]] = Field(
        default=UNSET, alias="EventCategories"
    )
    """Select the event category on which Insights should be enabled. If EventCategories is not provided, the specified
    Insights types are enabled on management API calls by default. If EventCategories is provided, the given event
    categories will overwrite the existing ones. For example, if a trail already has Insights enabled on management
    events, and then a PutInsightSelectors request is made with only data events specified in EventCategories, Insights
    on management events will be disabled."""


class InsightSelectorDict(TypedDict):
    insight_type: NotRequired[InsightTypeOrStr]
    event_categories: NotRequired[list[EventCategoryAwsCloudTrailOperationsApiOrStr]]
