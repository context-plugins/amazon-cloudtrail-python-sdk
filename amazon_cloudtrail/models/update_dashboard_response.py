from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_variant_tmprsn import TypeVariantTmprsnOrStr
from .refresh_schedule import RefreshSchedule, RefreshScheduleDict
from .widget import Widget, WidgetDict


class UpdateDashboardResponse(SdkBaseModel):
    dashboard_arn: Optional[str] = Field(default=UNSET, alias="DashboardArn")
    """The ARN for the dashboard."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name for the dashboard."""

    type_: Optional[TypeVariantTmprsnOrStr] = Field(default=UNSET, alias="Type")
    """The type of dashboard."""

    widgets: Optional[list[Widget]] = Field(default=UNSET, alias="Widgets")
    """An array of widgets for the dashboard."""

    refresh_schedule: Optional[RefreshSchedule] = Field(default=UNSET, alias="RefreshSchedule")
    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Indicates whether termination protection is enabled for the dashboard."""

    created_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTimestamp")
    """The timestamp that shows when the dashboard was created."""

    updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedTimestamp")
    """The timestamp that shows when the dashboard was updated."""


class UpdateDashboardResponseDict(TypedDict):
    dashboard_arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeVariantTmprsnOrStr]
    widgets: NotRequired[list[WidgetDict]]
    refresh_schedule: NotRequired[RefreshScheduleDict]
    termination_protection_enabled: NotRequired[bool]
    created_timestamp: NotRequired[RFC3339DateTime]
    updated_timestamp: NotRequired[RFC3339DateTime]
