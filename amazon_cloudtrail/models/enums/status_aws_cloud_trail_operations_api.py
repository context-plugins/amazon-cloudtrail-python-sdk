from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloudTrailOperationsApi(str, Enum):
    """The status of the import."""

    FAILED = "FAILED"
    RETRY = "RETRY"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


StatusAwsCloudTrailOperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsCloudTrailOperationsApi | str, open_enum_validator(StatusAwsCloudTrailOperationsApi)
]
