from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteEventDataStoreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteEventDataStoreError:
    def map(self, status_code: int, content: bytes) -> DeleteEventDataStoreErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_event_data_store_error_mapper: Final[ErrorMapper[DeleteEventDataStoreErrorBody]] = _DeleteEventDataStoreError()
