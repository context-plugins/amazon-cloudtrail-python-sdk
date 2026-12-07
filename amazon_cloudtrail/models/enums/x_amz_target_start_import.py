from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartImport(str, Enum):
    CLOUD_TRAIL_20131101_START_IMPORT = "CloudTrail_20131101.StartImport"

    __str__ = str.__str__


XAmzTargetStartImportOrStr: TypeAlias = Annotated[
    XAmzTargetStartImport | str, open_enum_validator(XAmzTargetStartImport)
]
