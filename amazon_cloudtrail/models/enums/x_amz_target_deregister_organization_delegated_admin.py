from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeregisterOrganizationDelegatedAdmin(str, Enum):
    CLOUD_TRAIL_20131101_DEREGISTER_ORGANIZATION_DELEGATED_ADMIN = "CloudTrail_20131101.DeregisterOrganizationDelegatedAdmin"

    __str__ = str.__str__


XAmzTargetDeregisterOrganizationDelegatedAdminOrStr: TypeAlias = Annotated[
    XAmzTargetDeregisterOrganizationDelegatedAdmin | str,
    open_enum_validator(XAmzTargetDeregisterOrganizationDelegatedAdmin),
]
