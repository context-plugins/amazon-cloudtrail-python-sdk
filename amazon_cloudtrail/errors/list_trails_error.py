from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTrailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTrailsError:
    def map(self, status_code: int, content: bytes) -> ListTrailsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_trails_error_mapper: Final[ErrorMapper[ListTrailsErrorBody]] = _ListTrailsError()
