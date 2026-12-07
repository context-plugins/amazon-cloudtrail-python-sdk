from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTags(str, Enum):
    CLOUD_TRAIL_20131101_LIST_TAGS = "CloudTrail_20131101.ListTags"

    __str__ = str.__str__


XAmzTargetListTagsOrStr: TypeAlias = Annotated[XAmzTargetListTags | str, open_enum_validator(XAmzTargetListTags)]
