from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDashboardErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDashboardError:
    def map(self, status_code: int, content: bytes) -> CreateDashboardErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_dashboard_error_mapper: Final[ErrorMapper[CreateDashboardErrorBody]] = _CreateDashboardError()
