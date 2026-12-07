from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InsightTypeVariantYaqqdq(str, Enum):
    """The type of CloudTrail Insights event, which is either ApiCallRateInsight or ApiErrorRateInsight. The
    ApiCallRateInsight Insights type analyzes write-only management API calls that are aggregated per minute against a
    baseline API call volume. The ApiErrorRateInsight Insights type analyzes management API calls that result in error
    codes."""

    API_CALL_RATE_INSIGHT = "ApiCallRateInsight"
    API_ERROR_RATE_INSIGHT = "ApiErrorRateInsight"

    __str__ = str.__str__


InsightTypeVariantYaqqdqOrStr: TypeAlias = Annotated[
    InsightTypeVariantYaqqdq | str, open_enum_validator(InsightTypeVariantYaqqdq)
]
