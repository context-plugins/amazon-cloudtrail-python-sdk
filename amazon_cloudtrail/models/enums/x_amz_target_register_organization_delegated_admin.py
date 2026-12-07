from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterOrganizationDelegatedAdmin(str, Enum):
    CLOUD_TRAIL_20131101_REGISTER_ORGANIZATION_DELEGATED_ADMIN = "CloudTrail_20131101.RegisterOrganizationDelegatedAdmin"

    __str__ = str.__str__


XAmzTargetRegisterOrganizationDelegatedAdminOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterOrganizationDelegatedAdmin | str,
    open_enum_validator(XAmzTargetRegisterOrganizationDelegatedAdmin),
]
