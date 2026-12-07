from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListQueriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListQueriesError:
    def map(self, status_code: int, content: bytes) -> ListQueriesErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_queries_error_mapper: Final[ErrorMapper[ListQueriesErrorBody]] = _ListQueriesError()
