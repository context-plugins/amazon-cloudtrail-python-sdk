from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCloudTrailOperationsApi(str, Enum):
    """Specifies the type of the event record field in ContextKeySelector. Valid values include RequestContext,
    TagContext."""

    TAG_CONTEXT = "TagContext"
    REQUEST_CONTEXT = "RequestContext"

    __str__ = str.__str__


TypeAwsCloudTrailOperationsApiOrStr: TypeAlias = Annotated[
    TypeAwsCloudTrailOperationsApi | str, open_enum_validator(TypeAwsCloudTrailOperationsApi)
]
