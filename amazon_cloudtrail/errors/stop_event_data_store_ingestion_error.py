from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopEventDataStoreIngestionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopEventDataStoreIngestionError:
    def map(self, status_code: int, content: bytes) -> StopEventDataStoreIngestionErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_event_data_store_ingestion_error_mapper: Final[
    ErrorMapper[StopEventDataStoreIngestionErrorBody]
] = _StopEventDataStoreIngestionError()
