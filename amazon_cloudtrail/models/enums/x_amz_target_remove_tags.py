from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveTags(str, Enum):
    CLOUD_TRAIL_20131101_REMOVE_TAGS = "CloudTrail_20131101.RemoveTags"

    __str__ = str.__str__


XAmzTargetRemoveTagsOrStr: TypeAlias = Annotated[XAmzTargetRemoveTags | str, open_enum_validator(XAmzTargetRemoveTags)]
