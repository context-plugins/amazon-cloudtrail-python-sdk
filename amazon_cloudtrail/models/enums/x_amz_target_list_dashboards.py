from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDashboards(str, Enum):
    CLOUD_TRAIL_20131101_LIST_DASHBOARDS = "CloudTrail_20131101.ListDashboards"

    __str__ = str.__str__


XAmzTargetListDashboardsOrStr: TypeAlias = Annotated[
    XAmzTargetListDashboards | str, open_enum_validator(XAmzTargetListDashboards)
]
