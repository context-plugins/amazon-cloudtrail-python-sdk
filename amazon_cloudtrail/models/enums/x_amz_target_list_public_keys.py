from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPublicKeys(str, Enum):
    CLOUD_TRAIL_20131101_LIST_PUBLIC_KEYS = "CloudTrail_20131101.ListPublicKeys"

    __str__ = str.__str__


XAmzTargetListPublicKeysOrStr: TypeAlias = Annotated[
    XAmzTargetListPublicKeys | str, open_enum_validator(XAmzTargetListPublicKeys)
]
