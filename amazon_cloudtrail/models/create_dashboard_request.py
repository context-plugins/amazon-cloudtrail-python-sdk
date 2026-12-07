from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .refresh_schedule import RefreshSchedule, RefreshScheduleDict
from .request_widget import RequestWidget, RequestWidgetDict
from .tag_model import TagModel, TagModelDict


class CreateDashboardRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the dashboard. The name must be unique to your account. To create the Highlights dashboard, the name
    must be AWSCloudTrail-Highlights."""

    refresh_schedule: Optional[RefreshSchedule] = Field(default=UNSET, alias="RefreshSchedule")
    tags_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagsList")
    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Specifies whether termination protection is enabled for the dashboard. If termination protection is enabled, you
    cannot delete the dashboard until termination protection is disabled."""

    widgets: Optional[list[RequestWidget]] = Field(default=UNSET, alias="Widgets")
    """An array of widgets for a custom dashboard. A custom dashboard can have a maximum of ten widgets. You do not need
    to specify widgets for the Highlights dashboard."""


class CreateDashboardRequestDict(TypedDict):
    name: str
    refresh_schedule: NotRequired[RefreshScheduleDict]
    tags_list: NotRequired[list[TagModelDict]]
    termination_protection_enabled: NotRequired[bool]
    widgets: NotRequired[list[RequestWidgetDict]]
