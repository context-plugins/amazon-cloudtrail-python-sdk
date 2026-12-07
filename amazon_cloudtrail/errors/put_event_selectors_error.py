from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutEventSelectorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutEventSelectorsError:
    def map(self, status_code: int, content: bytes) -> PutEventSelectorsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_event_selectors_error_mapper: Final[ErrorMapper[PutEventSelectorsErrorBody]] = _PutEventSelectorsError()
