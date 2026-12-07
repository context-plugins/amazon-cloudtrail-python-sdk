from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListImportFailuresErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListImportFailuresError:
    def map(self, status_code: int, content: bytes) -> ListImportFailuresErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_import_failures_error_mapper: Final[ErrorMapper[ListImportFailuresErrorBody]] = _ListImportFailuresError()
