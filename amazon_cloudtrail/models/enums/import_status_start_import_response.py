from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportStatusStartImportResponse(str, Enum):
    """Shows the status of the import after a StartImport request. An import finishes with a status of COMPLETED if
    there were no failures, or FAILED if there were failures."""

    INITIALIZING = "INITIALIZING"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    STOPPED = "STOPPED"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


ImportStatusStartImportResponseOrStr: TypeAlias = Annotated[
    ImportStatusStartImportResponse | str, open_enum_validator(ImportStatusStartImportResponse)
]
