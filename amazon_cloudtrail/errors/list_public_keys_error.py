from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPublicKeysErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPublicKeysError:
    def map(self, status_code: int, content: bytes) -> ListPublicKeysErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_public_keys_error_mapper: Final[ErrorMapper[ListPublicKeysErrorBody]] = _ListPublicKeysError()
