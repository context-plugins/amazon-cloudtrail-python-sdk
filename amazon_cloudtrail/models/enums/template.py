from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Template(str, Enum):
    API_ACTIVITY = "API_ACTIVITY"
    RESOURCE_ACCESS = "RESOURCE_ACCESS"
    USER_ACTIONS = "USER_ACTIONS"

    __str__ = str.__str__


TemplateOrStr: TypeAlias = Annotated[Template | str, open_enum_validator(Template)]
