from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_cloud_trail_dashboard_api import TypeAwsCloudTrailDashboardApiOrStr
from .refresh_schedule import RefreshSchedule, RefreshScheduleDict
from .tag_model import TagModel, TagModelDict
from .widget import Widget, WidgetDict


class CreateDashboardResponse(SdkBaseModel):
    dashboard_arn: Optional[str] = Field(default=UNSET, alias="DashboardArn")
    """The ARN for the dashboard."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the dashboard."""

    type_: Optional[TypeAwsCloudTrailDashboardApiOrStr] = Field(default=UNSET, alias="Type")
    """The dashboard type."""

    widgets: Optional[list[Widget]] = Field(default=UNSET, alias="Widgets")
    """An array of widgets for the dashboard."""

    tags_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagsList")
    refresh_schedule: Optional[RefreshSchedule] = Field(default=UNSET, alias="RefreshSchedule")
    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Indicates whether termination protection is enabled for the dashboard."""


class CreateDashboardResponseDict(TypedDict):
    dashboard_arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeAwsCloudTrailDashboardApiOrStr]
    widgets: NotRequired[list[WidgetDict]]
    tags_list: NotRequired[list[TagModelDict]]
    refresh_schedule: NotRequired[RefreshScheduleDict]
    termination_protection_enabled: NotRequired[bool]
