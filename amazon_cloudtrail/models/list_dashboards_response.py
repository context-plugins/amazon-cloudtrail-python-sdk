from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dashboard_detail import DashboardDetail, DashboardDetailDict


class ListDashboardsResponse(SdkBaseModel):
    dashboards: Optional[list[DashboardDetail]] = Field(default=UNSET, alias="Dashboards")
    """Contains information about dashboards in the account, in the current Region that match the applied filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of dashboard results."""


class ListDashboardsResponseDict(TypedDict):
    dashboards: NotRequired[list[DashboardDetailDict]]
    next_token: NotRequired[str]
