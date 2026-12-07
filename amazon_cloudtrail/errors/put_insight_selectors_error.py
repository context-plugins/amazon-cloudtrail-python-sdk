from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutInsightSelectorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutInsightSelectorsError:
    def map(self, status_code: int, content: bytes) -> PutInsightSelectorsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_insight_selectors_error_mapper: Final[ErrorMapper[PutInsightSelectorsErrorBody]] = _PutInsightSelectorsError()
