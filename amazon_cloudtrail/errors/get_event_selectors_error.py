from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEventSelectorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEventSelectorsError:
    def map(self, status_code: int, content: bytes) -> GetEventSelectorsErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_event_selectors_error_mapper: Final[ErrorMapper[GetEventSelectorsErrorBody]] = _GetEventSelectorsError()
