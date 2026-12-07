from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEventDataStoreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEventDataStoreError:
    def map(self, status_code: int, content: bytes) -> GetEventDataStoreErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_event_data_store_error_mapper: Final[ErrorMapper[GetEventDataStoreErrorBody]] = _GetEventDataStoreError()
