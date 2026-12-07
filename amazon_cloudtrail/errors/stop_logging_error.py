from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopLoggingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopLoggingError:
    def map(self, status_code: int, content: bytes) -> StopLoggingErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_logging_error_mapper: Final[ErrorMapper[StopLoggingErrorBody]] = _StopLoggingError()
