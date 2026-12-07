from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateEventDataStoreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateEventDataStoreError:
    def map(self, status_code: int, content: bytes) -> UpdateEventDataStoreErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_event_data_store_error_mapper: Final[ErrorMapper[UpdateEventDataStoreErrorBody]] = _UpdateEventDataStoreError()
