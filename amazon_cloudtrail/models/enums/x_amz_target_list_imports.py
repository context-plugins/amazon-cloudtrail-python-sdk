from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListImports(str, Enum):
    CLOUD_TRAIL_20131101_LIST_IMPORTS = "CloudTrail_20131101.ListImports"

    __str__ = str.__str__


XAmzTargetListImportsOrStr: TypeAlias = Annotated[
    XAmzTargetListImports | str, open_enum_validator(XAmzTargetListImports)
]
