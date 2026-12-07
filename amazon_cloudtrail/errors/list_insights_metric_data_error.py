from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListInsightsMetricDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListInsightsMetricDataError:
    def map(self, status_code: int, content: bytes) -> ListInsightsMetricDataErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_insights_metric_data_error_mapper: Final[
    ErrorMapper[ListInsightsMetricDataErrorBody]
] = _ListInsightsMetricDataError()
