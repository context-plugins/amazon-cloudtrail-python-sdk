from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableFederationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableFederationError:
    def map(self, status_code: int, content: bytes) -> DisableFederationErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_federation_error_mapper: Final[ErrorMapper[DisableFederationErrorBody]] = _DisableFederationError()
