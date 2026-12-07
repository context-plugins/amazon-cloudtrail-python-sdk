from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartDashboardRefreshResponse(SdkBaseModel):
    refresh_id: Optional[str] = Field(default=UNSET, alias="RefreshId")
    """The refresh ID for the dashboard."""


class StartDashboardRefreshResponseDict(TypedDict):
    refresh_id: NotRequired[str]
