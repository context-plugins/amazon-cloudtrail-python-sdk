from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .refresh_schedule_frequency import RefreshScheduleFrequency, RefreshScheduleFrequencyDict


class RefreshSchedule(SdkBaseModel):
    frequency: Optional[RefreshScheduleFrequency] = Field(default=UNSET, alias="Frequency")
    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """Specifies whether the refresh schedule is enabled. Set the value to ENABLED to enable the refresh schedule, or to
    DISABLED to turn off the refresh schedule."""

    time_of_day: Optional[str] = Field(default=UNSET, alias="TimeOfDay")
    """The time of day in UTC to run the schedule; for hourly only refer to minutes; default is 00:00."""


class RefreshScheduleDict(TypedDict):
    frequency: NotRequired[RefreshScheduleFrequencyDict]
    status: NotRequired[StatusOrStr]
    time_of_day: NotRequired[str]
