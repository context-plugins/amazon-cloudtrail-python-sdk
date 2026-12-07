from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateTrailErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateTrailError:
    def map(self, status_code: int, content: bytes) -> UpdateTrailErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_trail_error_mapper: Final[ErrorMapper[UpdateTrailErrorBody]] = _UpdateTrailError()
