from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataType(str, Enum):
    """Type of data points to return. Valid values are NonZeroData and FillWithZeros. The default is NonZeroData."""

    FILL_WITH_ZEROS = "FillWithZeros"
    NON_ZERO_DATA = "NonZeroData"

    __str__ = str.__str__


DataTypeOrStr: TypeAlias = Annotated[DataType | str, open_enum_validator(DataType)]
