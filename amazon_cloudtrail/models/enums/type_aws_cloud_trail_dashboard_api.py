from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCloudTrailDashboardApi(str, Enum):
    """The dashboard type."""

    MANAGED = "MANAGED"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TypeAwsCloudTrailDashboardApiOrStr: TypeAlias = Annotated[
    TypeAwsCloudTrailDashboardApi | str, open_enum_validator(TypeAwsCloudTrailDashboardApi)
]
