from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantTmprsn(str, Enum):
    """The type of dashboard."""

    MANAGED = "MANAGED"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TypeVariantTmprsnOrStr: TypeAlias = Annotated[TypeVariantTmprsn | str, open_enum_validator(TypeVariantTmprsn)]
