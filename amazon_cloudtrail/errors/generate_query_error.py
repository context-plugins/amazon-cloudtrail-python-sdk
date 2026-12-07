from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateQueryError:
    def map(self, status_code: int, content: bytes) -> GenerateQueryErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_query_error_mapper: Final[ErrorMapper[GenerateQueryErrorBody]] = _GenerateQueryError()
