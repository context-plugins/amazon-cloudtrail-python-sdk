from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListChannelsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListChannelsError:
    def map(self, status_code: int, content: bytes) -> ListChannelsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_channels_error_mapper: Final[ErrorMapper[ListChannelsErrorBody]] = _ListChannelsError()
