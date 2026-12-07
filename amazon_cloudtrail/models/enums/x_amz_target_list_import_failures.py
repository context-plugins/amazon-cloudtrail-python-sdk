from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListImportFailures(str, Enum):
    CLOUD_TRAIL_20131101_LIST_IMPORT_FAILURES = "CloudTrail_20131101.ListImportFailures"

    __str__ = str.__str__


XAmzTargetListImportFailuresOrStr: TypeAlias = Annotated[
    XAmzTargetListImportFailures | str, open_enum_validator(XAmzTargetListImportFailures)
]
