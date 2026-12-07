from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FederationStatusAwsCloudTrailOperationsApi(str, Enum):
    """The federation status."""

    ENABLING = "ENABLING"
    ENABLED = "ENABLED"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"

    __str__ = str.__str__


FederationStatusAwsCloudTrailOperationsApiOrStr: TypeAlias = Annotated[
    FederationStatusAwsCloudTrailOperationsApi | str, open_enum_validator(FederationStatusAwsCloudTrailOperationsApi)
]
