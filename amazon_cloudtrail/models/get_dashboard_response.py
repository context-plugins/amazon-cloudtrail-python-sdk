from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_dashboard_response import StatusGetDashboardResponseOrStr
from .enums.type_variant_tmprsn import TypeVariantTmprsnOrStr
from .refresh_schedule import RefreshSchedule, RefreshScheduleDict
from .widget import Widget, WidgetDict


class GetDashboardResponse(SdkBaseModel):
    dashboard_arn: Optional[str] = Field(default=UNSET, alias="DashboardArn")
    """The ARN for the dashboard."""

    type_: Optional[TypeVariantTmprsnOrStr] = Field(default=UNSET, alias="Type")
    """The type of dashboard."""

    status: Optional[StatusGetDashboardResponseOrStr] = Field(default=UNSET, alias="Status")
    """The status of the dashboard."""

    widgets: Optional[list[Widget]] = Field(default=UNSET, alias="Widgets")
    """An array of widgets for the dashboard."""

    refresh_schedule: Optional[RefreshSchedule] = Field(default=UNSET, alias="RefreshSchedule")
    created_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTimestamp")
    """The timestamp that shows when the dashboard was created."""

    updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedTimestamp")
    """The timestamp that shows when the dashboard was last updated."""

    last_refresh_id: Optional[str] = Field(default=UNSET, alias="LastRefreshId")
    """The ID of the last dashboard refresh."""

    last_refresh_failure_reason: Optional[str] = Field(default=UNSET, alias="LastRefreshFailureReason")
    """Provides information about failures for the last scheduled refresh."""

    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Indicates whether termination protection is enabled for the dashboard."""


class GetDashboardResponseDict(TypedDict):
    dashboard_arn: NotRequired[str]
    type_: NotRequired[TypeVariantTmprsnOrStr]
    status: NotRequired[StatusGetDashboardResponseOrStr]
    widgets: NotRequired[list[WidgetDict]]
    refresh_schedule: NotRequired[RefreshScheduleDict]
    created_timestamp: NotRequired[RFC3339DateTime]
    updated_timestamp: NotRequired[RFC3339DateTime]
    last_refresh_id: NotRequired[str]
    last_refresh_failure_reason: NotRequired[str]
    termination_protection_enabled: NotRequired[bool]
