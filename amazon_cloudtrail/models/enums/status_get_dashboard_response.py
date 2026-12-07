from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetDashboardResponse(str, Enum):
    """The status of the dashboard."""

    CREATING = "CREATING"
    CREATED = "CREATED"
    UPDATING = "UPDATING"
    UPDATED = "UPDATED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusGetDashboardResponseOrStr: TypeAlias = Annotated[
    StatusGetDashboardResponse | str, open_enum_validator(StatusGetDashboardResponse)
]
