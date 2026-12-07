from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .refresh_schedule import RefreshSchedule, RefreshScheduleDict
from .request_widget import RequestWidget, RequestWidgetDict


class UpdateDashboardRequest(SdkBaseModel):
    dashboard_id: str = Field(alias="DashboardId")
    """The name or ARN of the dashboard."""

    widgets: Optional[list[RequestWidget]] = Field(default=UNSET, alias="Widgets")
    """An array of widgets for the dashboard. A custom dashboard can have a maximum of 10 widgets. To add new widgets,
    pass in an array that includes the existing widgets along with any new widgets. Run the GetDashboard operation to
    get the list of widgets for the dashboard. To remove widgets, pass in an array that includes the existing widgets
    minus the widgets you want removed."""

    refresh_schedule: Optional[RefreshSchedule] = Field(default=UNSET, alias="RefreshSchedule")
    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Specifies whether termination protection is enabled for the dashboard. If termination protection is enabled, you
    cannot delete the dashboard until termination protection is disabled."""


class UpdateDashboardRequestDict(TypedDict):
    dashboard_id: str
    widgets: NotRequired[list[RequestWidgetDict]]
    refresh_schedule: NotRequired[RefreshScheduleDict]
    termination_protection_enabled: NotRequired[bool]
