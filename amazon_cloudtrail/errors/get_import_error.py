from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetImportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetImportError:
    def map(self, status_code: int, content: bytes) -> GetImportErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_import_error_mapper: Final[ErrorMapper[GetImportErrorBody]] = _GetImportError()
