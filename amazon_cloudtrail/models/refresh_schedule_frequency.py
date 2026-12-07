from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit import UnitOrStr


class RefreshScheduleFrequency(SdkBaseModel):
    unit: Optional[UnitOrStr] = Field(default=UNSET, alias="Unit")
    """The unit to use for the refresh. For custom dashboards, the unit can be HOURS or DAYS. For the Highlights
    dashboard, the Unit must be HOURS."""

    value: Optional[int] = Field(default=UNSET, alias="Value")
    """The value for the refresh schedule. For custom dashboards, the following values are valid when the unit is HOURS:
    1, 6, 12, 24 For custom dashboards, the only valid value when the unit is DAYS is 1. For the Highlights dashboard,
    the Value must be 6."""


class RefreshScheduleFrequencyDict(TypedDict):
    unit: NotRequired[UnitOrStr]
    value: NotRequired[int]
