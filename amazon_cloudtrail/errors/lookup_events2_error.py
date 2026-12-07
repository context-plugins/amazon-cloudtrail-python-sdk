from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

LookupEvents2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _LookupEvents2Error:
    def map(self, status_code: int, content: bytes) -> LookupEvents2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


lookup_events2_error_mapper: Final[ErrorMapper[LookupEvents2ErrorBody]] = _LookupEvents2Error()
