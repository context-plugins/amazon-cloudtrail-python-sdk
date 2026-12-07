from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetInsightSelectorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetInsightSelectorsError:
    def map(self, status_code: int, content: bytes) -> GetInsightSelectorsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_insight_selectors_error_mapper: Final[ErrorMapper[GetInsightSelectorsErrorBody]] = _GetInsightSelectorsError()
