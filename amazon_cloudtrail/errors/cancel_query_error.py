from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelQueryError:
    def map(self, status_code: int, content: bytes) -> CancelQueryErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_query_error_mapper: Final[ErrorMapper[CancelQueryErrorBody]] = _CancelQueryError()
