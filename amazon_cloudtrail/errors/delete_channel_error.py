from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteChannelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteChannelError:
    def map(self, status_code: int, content: bytes) -> DeleteChannelErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_channel_error_mapper: Final[ErrorMapper[DeleteChannelErrorBody]] = _DeleteChannelError()
