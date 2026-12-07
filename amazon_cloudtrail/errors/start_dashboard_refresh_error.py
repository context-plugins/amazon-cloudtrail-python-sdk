from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartDashboardRefreshErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartDashboardRefreshError:
    def map(self, status_code: int, content: bytes) -> StartDashboardRefreshErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_dashboard_refresh_error_mapper: Final[ErrorMapper[StartDashboardRefreshErrorBody]] = _StartDashboardRefreshError()
