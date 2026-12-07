from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateEventDataStoreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateEventDataStoreError:
    def map(self, status_code: int, content: bytes) -> CreateEventDataStoreErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_event_data_store_error_mapper: Final[ErrorMapper[CreateEventDataStoreErrorBody]] = _CreateEventDataStoreError()
