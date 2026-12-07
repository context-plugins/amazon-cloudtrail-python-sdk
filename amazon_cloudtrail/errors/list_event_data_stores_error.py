from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEventDataStoresErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEventDataStoresError:
    def map(self, status_code: int, content: bytes) -> ListEventDataStoresErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_event_data_stores_error_mapper: Final[ErrorMapper[ListEventDataStoresErrorBody]] = _ListEventDataStoresError()
