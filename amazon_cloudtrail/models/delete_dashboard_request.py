from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDashboardRequest(SdkBaseModel):
    dashboard_id: str = Field(alias="DashboardId")
    """The name or ARN for the dashboard."""


class DeleteDashboardRequestDict(TypedDict):
    dashboard_id: str
