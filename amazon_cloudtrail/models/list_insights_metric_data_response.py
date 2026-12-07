from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.insight_type_variant_yaqqdq import InsightTypeVariantYaqqdqOrStr


class ListInsightsMetricDataResponse(SdkBaseModel):
    trail_arn: Optional[str] = Field(default=UNSET, alias="TrailARN")
    """Specifies the ARN of the trail. This is only returned when Insights is enabled on a trail logging data events."""

    event_source: Optional[str] = Field(default=UNSET, alias="EventSource")
    """The Amazon Web Services service to which the request was made, such as iam.amazonaws.com or s3.amazonaws.com."""

    event_name: Optional[str] = Field(default=UNSET, alias="EventName")
    """The name of the event, typically the Amazon Web Services API on which unusual levels of activity were
    recorded."""

    insight_type: Optional[InsightTypeVariantYaqqdqOrStr] = Field(default=UNSET, alias="InsightType")
    """The type of CloudTrail Insights event, which is either ApiCallRateInsight or ApiErrorRateInsight. The
    ApiCallRateInsight Insights type analyzes write-only management API calls that are aggregated per minute against a
    baseline API call volume. The ApiErrorRateInsight Insights type analyzes management API calls that result in error
    codes."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """Only returned if InsightType parameter was set to ApiErrorRateInsight. If returning metrics for the
    ApiErrorRateInsight Insights type, this is the error to retrieve data for. For example, AccessDenied."""

    timestamps: Optional[list[RFC3339DateTime]] = Field(default=UNSET, alias="Timestamps")
    """List of timestamps at intervals corresponding to the specified time period."""

    values: Optional[list[float]] = Field(default=UNSET, alias="Values")
    """List of values representing the API call rate or error rate at each timestamp. The number of values is equal to
    the number of timestamps."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Only returned if the full results could not be returned in a single query. You can set the NextToken parameter in
    the next request to this value to continue retrieval."""


class ListInsightsMetricDataResponseDict(TypedDict):
    trail_arn: NotRequired[str]
    event_source: NotRequired[str]
    event_name: NotRequired[str]
    insight_type: NotRequired[InsightTypeVariantYaqqdqOrStr]
    error_code: NotRequired[str]
    timestamps: NotRequired[list[RFC3339DateTime]]
    values: NotRequired[list[float]]
    next_token: NotRequired[str]
