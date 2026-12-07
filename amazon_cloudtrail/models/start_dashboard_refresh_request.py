from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartDashboardRefreshRequest(SdkBaseModel):
    dashboard_id: str = Field(alias="DashboardId")
    """The name or ARN of the dashboard."""

    query_parameter_values: Optional[dict[str, str]] = Field(default=UNSET, alias="QueryParameterValues")
    """The query parameter values for the dashboard For custom dashboards, the following query parameters are valid:
    $StartTime$, $EndTime$, and $Period$. For managed dashboards, the following query parameters are valid: $StartTime$,
    $EndTime$, $Period$, and $EventDataStoreId$. The $EventDataStoreId$ query parameter is required."""


class StartDashboardRefreshRequestDict(TypedDict):
    dashboard_id: str
    query_parameter_values: NotRequired[dict[str, str]]
