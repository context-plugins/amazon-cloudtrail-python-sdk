from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .imports_list_item import ImportsListItem, ImportsListItemDict


class ListImportsResponse(SdkBaseModel):
    imports: Optional[list[ImportsListItem]] = Field(default=UNSET, alias="Imports")
    """The list of returned imports."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of import results."""


class ListImportsResponseDict(TypedDict):
    imports: NotRequired[list[ImportsListItemDict]]
    next_token: NotRequired[str]
