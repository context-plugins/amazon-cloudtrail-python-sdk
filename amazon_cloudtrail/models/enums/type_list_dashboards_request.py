from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListDashboardsRequest(str, Enum):
    """Specify a dashboard type to filter on: CUSTOM or MANAGED."""

    MANAGED = "MANAGED"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TypeListDashboardsRequestOrStr: TypeAlias = Annotated[
    TypeListDashboardsRequest | str, open_enum_validator(TypeListDashboardsRequest)
]
