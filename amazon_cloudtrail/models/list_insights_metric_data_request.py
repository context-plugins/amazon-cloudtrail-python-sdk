from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.data_type import DataTypeOrStr
from .enums.insight_type_variant_yaqqdq import InsightTypeVariantYaqqdqOrStr


class ListInsightsMetricDataRequest(SdkBaseModel):
    trail_name: Optional[str] = Field(default=UNSET, alias="TrailName")
    """The Amazon Resource Name(ARN) or name of the trail for which you want to retrieve Insights metrics data. This
    parameter should only be provided to fetch Insights metrics data generated on trails logging data events. This
    parameter is not required for Insights metric data generated on trails logging management events."""

    event_source: str = Field(alias="EventSource")
    """The Amazon Web Services service to which the request was made, such as iam.amazonaws.com or s3.amazonaws.com."""

    event_name: str = Field(alias="EventName")
    """The name of the event, typically the Amazon Web Services API on which unusual levels of activity were
    recorded."""

    insight_type: InsightTypeVariantYaqqdqOrStr = Field(alias="InsightType")
    """The type of CloudTrail Insights event, which is either ApiCallRateInsight or ApiErrorRateInsight. The
    ApiCallRateInsight Insights type analyzes write-only management API calls that are aggregated per minute against a
    baseline API call volume. The ApiErrorRateInsight Insights type analyzes management API calls that result in error
    codes."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """Conditionally required if the InsightType parameter is set to ApiErrorRateInsight. If returning metrics for the
    ApiErrorRateInsight Insights type, this is the error to retrieve data for. For example, AccessDenied."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Specifies, in UTC, the start time for time-series data. The value specified is inclusive; results include data
    points with the specified time stamp. The default is 90 days before the time of request."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """Specifies, in UTC, the end time for time-series data. The value specified is exclusive; results include data
    points up to the specified time stamp. The default is the time of request."""

    period: Optional[int] = Field(default=UNSET, alias="Period")
    """Granularity of data to retrieve, in seconds. Valid values are 60, 300, and 3600. If you specify any other value,
    you will get an error. The default is 3600 seconds."""

    data_type: Optional[DataTypeOrStr] = Field(default=UNSET, alias="DataType")
    """Type of data points to return. Valid values are NonZeroData and FillWithZeros. The default is NonZeroData."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of data points to return. Valid values are integers from 1 to 21600. The default value is
    21600."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Returned if all datapoints can't be returned in a single call. For example, due to reaching MaxResults. Add this
    parameter to the request to continue retrieving results starting from the last evaluated point."""


class ListInsightsMetricDataRequestDict(TypedDict):
    trail_name: NotRequired[str]
    event_source: str
    event_name: str
    insight_type: InsightTypeVariantYaqqdqOrStr
    error_code: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    period: NotRequired[int]
    data_type: NotRequired[DataTypeOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
