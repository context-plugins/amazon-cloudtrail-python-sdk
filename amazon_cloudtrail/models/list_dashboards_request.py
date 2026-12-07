from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_list_dashboards_request import TypeListDashboardsRequestOrStr


class ListDashboardsRequest(SdkBaseModel):
    name_prefix: Optional[str] = Field(default=UNSET, alias="NamePrefix")
    """Specify a name prefix to filter on."""

    type_: Optional[TypeListDashboardsRequestOrStr] = Field(default=UNSET, alias="Type")
    """Specify a dashboard type to filter on: CUSTOM or MANAGED."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of dashboard results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of dashboards to display on a single page."""


class ListDashboardsRequestDict(TypedDict):
    name_prefix: NotRequired[str]
    type_: NotRequired[TypeListDashboardsRequestOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
