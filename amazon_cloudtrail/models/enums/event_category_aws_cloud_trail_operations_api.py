from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventCategoryAwsCloudTrailOperationsApi(str, Enum):
    MANAGEMENT = "Management"
    DATA = "Data"

    __str__ = str.__str__


EventCategoryAwsCloudTrailOperationsApiOrStr: TypeAlias = Annotated[
    EventCategoryAwsCloudTrailOperationsApi | str, open_enum_validator(EventCategoryAwsCloudTrailOperationsApi)
]
