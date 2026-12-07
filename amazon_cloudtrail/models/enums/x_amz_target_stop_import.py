from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopImport(str, Enum):
    CLOUD_TRAIL_20131101_STOP_IMPORT = "CloudTrail_20131101.StopImport"

    __str__ = str.__str__


XAmzTargetStopImportOrStr: TypeAlias = Annotated[XAmzTargetStopImport | str, open_enum_validator(XAmzTargetStopImport)]
