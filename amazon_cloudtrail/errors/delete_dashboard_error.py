from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDashboardErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDashboardError:
    def map(self, status_code: int, content: bytes) -> DeleteDashboardErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_dashboard_error_mapper: Final[ErrorMapper[DeleteDashboardErrorBody]] = _DeleteDashboardError()
