from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_failure_list_item import ImportFailureListItem, ImportFailureListItemDict


class ListImportFailuresResponse(SdkBaseModel):
    failures: Optional[list[ImportFailureListItem]] = Field(default=UNSET, alias="Failures")
    """Contains information about the import failures."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of results."""


class ListImportFailuresResponseDict(TypedDict):
    failures: NotRequired[list[ImportFailureListItemDict]]
    next_token: NotRequired[str]
