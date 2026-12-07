from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterOrganizationDelegatedAdminErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterOrganizationDelegatedAdminError:
    def map(self, status_code: int, content: bytes) -> DeregisterOrganizationDelegatedAdminErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_organization_delegated_admin_error_mapper: Final[
    ErrorMapper[DeregisterOrganizationDelegatedAdminErrorBody]
] = _DeregisterOrganizationDelegatedAdminError()
