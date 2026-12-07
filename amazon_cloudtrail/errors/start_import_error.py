from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartImportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartImportError:
    def map(self, status_code: int, content: bytes) -> StartImportErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_import_error_mapper: Final[ErrorMapper[StartImportErrorBody]] = _StartImportError()
