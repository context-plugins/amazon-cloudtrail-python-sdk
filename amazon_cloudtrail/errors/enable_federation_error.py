from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableFederationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableFederationError:
    def map(self, status_code: int, content: bytes) -> EnableFederationErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_federation_error_mapper: Final[ErrorMapper[EnableFederationErrorBody]] = _EnableFederationError()
