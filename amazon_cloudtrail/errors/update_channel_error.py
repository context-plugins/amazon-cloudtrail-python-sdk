from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateChannelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateChannelError:
    def map(self, status_code: int, content: bytes) -> UpdateChannelErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_channel_error_mapper: Final[ErrorMapper[UpdateChannelErrorBody]] = _UpdateChannelError()
