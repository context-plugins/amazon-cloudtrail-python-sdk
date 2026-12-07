from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

LookupEventsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _LookupEventsError:
    def map(self, status_code: int, content: bytes) -> LookupEventsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


lookup_events_error_mapper: Final[ErrorMapper[LookupEventsErrorBody]] = _LookupEventsError()
