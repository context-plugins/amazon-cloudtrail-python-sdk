from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGenerateQuery(str, Enum):
    CLOUD_TRAIL_20131101_GENERATE_QUERY = "CloudTrail_20131101.GenerateQuery"

    __str__ = str.__str__


XAmzTargetGenerateQueryOrStr: TypeAlias = Annotated[
    XAmzTargetGenerateQuery | str, open_enum_validator(XAmzTargetGenerateQuery)
]
