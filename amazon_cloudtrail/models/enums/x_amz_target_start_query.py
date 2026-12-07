from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartQuery(str, Enum):
    CLOUD_TRAIL_20131101_START_QUERY = "CloudTrail_20131101.StartQuery"

    __str__ = str.__str__


XAmzTargetStartQueryOrStr: TypeAlias = Annotated[XAmzTargetStartQuery | str, open_enum_validator(XAmzTargetStartQuery)]
