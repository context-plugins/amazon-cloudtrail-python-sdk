from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Widget(SdkBaseModel):
    query_alias: Optional[str] = Field(default=UNSET, alias="QueryAlias")
    """The query alias used to identify the query for the widget."""

    query_statement: Optional[str] = Field(default=UNSET, alias="QueryStatement")
    """The SQL query statement for the widget."""

    query_parameters: Optional[list[str]] = Field(default=UNSET, alias="QueryParameters")
    """The query parameters for the widget."""

    view_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="ViewProperties")
    """The view properties for the widget. For more information about view properties, see View properties for widgets
    in the CloudTrail User Guide.."""


class WidgetDict(TypedDict):
    query_alias: NotRequired[str]
    query_statement: NotRequired[str]
    query_parameters: NotRequired[list[str]]
    view_properties: NotRequired[dict[str, str]]
