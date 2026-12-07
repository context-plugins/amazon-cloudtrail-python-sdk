from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReadWriteType(str, Enum):
    """Specify if you want your trail to log read-only events, write-only events, or all. For example, the EC2
    GetConsoleOutput is a read-only API operation and RunInstances is a write-only API operation. By default, the value
    is All."""

    READ_ONLY = "ReadOnly"
    WRITE_ONLY = "WriteOnly"
    ALL = "All"

    __str__ = str.__str__


ReadWriteTypeOrStr: TypeAlias = Annotated[ReadWriteType | str, open_enum_validator(ReadWriteType)]
