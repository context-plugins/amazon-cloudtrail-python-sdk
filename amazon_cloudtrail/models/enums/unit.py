from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Unit(str, Enum):
    """The unit to use for the refresh. For custom dashboards, the unit can be HOURS or DAYS. For the Highlights
    dashboard, the Unit must be HOURS."""

    HOURS = "HOURS"
    DAYS = "DAYS"

    __str__ = str.__str__


UnitOrStr: TypeAlias = Annotated[Unit | str, open_enum_validator(Unit)]
