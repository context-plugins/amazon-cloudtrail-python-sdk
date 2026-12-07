from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEventConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEventConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetEventConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_event_configuration_error_mapper: Final[ErrorMapper[GetEventConfigurationErrorBody]] = _GetEventConfigurationError()
