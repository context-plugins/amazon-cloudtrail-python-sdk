from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InsightType(str, Enum):
    """The type of Insights events to log on a trail or event data store. ApiCallRateInsight and ApiErrorRateInsight are
    valid Insight types. The ApiCallRateInsight Insights type analyzes write-only management API calls or read and write
    data API calls that are aggregated per minute against a baseline API call volume. The ApiErrorRateInsight Insights
    type analyzes management and data API calls that result in error codes. The error is shown if the API call is
    unsuccessful."""

    API_CALL_RATE_INSIGHT = "ApiCallRateInsight"
    API_ERROR_RATE_INSIGHT = "ApiErrorRateInsight"

    __str__ = str.__str__


InsightTypeOrStr: TypeAlias = Annotated[InsightType | str, open_enum_validator(InsightType)]
