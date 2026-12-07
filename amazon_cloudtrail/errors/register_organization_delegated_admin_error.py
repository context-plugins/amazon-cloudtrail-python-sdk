from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterOrganizationDelegatedAdminErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterOrganizationDelegatedAdminError:
    def map(self, status_code: int, content: bytes) -> RegisterOrganizationDelegatedAdminErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_organization_delegated_admin_error_mapper: Final[
    ErrorMapper[RegisterOrganizationDelegatedAdminErrorBody]
] = _RegisterOrganizationDelegatedAdminError()
