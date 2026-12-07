from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestWidget(SdkBaseModel):
    query_statement: str = Field(alias="QueryStatement")
    """The query statement for the widget. For custom dashboard widgets, you can query across multiple event data stores
    as long as all event data stores exist in your account. When a query uses ? with eventTime, ? must be surrounded by
    single quotes as follows: '?'."""

    query_parameters: Optional[list[str]] = Field(default=UNSET, alias="QueryParameters")
    """The optional query parameters. The following query parameters are valid: $StartTime$, $EndTime$, and $Period$."""

    view_properties: dict[str, str] = Field(alias="ViewProperties")
    """The view properties for the widget. For more information about view properties, see View properties for widgets
    in the CloudTrail User Guide."""


class RequestWidgetDict(TypedDict):
    query_statement: str
    query_parameters: NotRequired[list[str]]
    view_properties: dict[str, str]
