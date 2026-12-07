from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SearchSampleQueriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SearchSampleQueriesError:
    def map(self, status_code: int, content: bytes) -> SearchSampleQueriesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


search_sample_queries_error_mapper: Final[ErrorMapper[SearchSampleQueriesErrorBody]] = _SearchSampleQueriesError()
