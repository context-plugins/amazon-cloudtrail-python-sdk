from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateTrailErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateTrailError:
    def map(self, status_code: int, content: bytes) -> CreateTrailErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_trail_error_mapper: Final[ErrorMapper[CreateTrailErrorBody]] = _CreateTrailError()
