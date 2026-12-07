from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.import_status import ImportStatusOrStr


class ListImportsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of imports to display on a single page."""

    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The ARN of the destination event data store."""

    import_status: Optional[ImportStatusOrStr] = Field(default=UNSET, alias="ImportStatus")
    """The status of the import."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of import results."""


class ListImportsRequestDict(TypedDict):
    max_results: NotRequired[int]
    destination: NotRequired[str]
    import_status: NotRequired[ImportStatusOrStr]
    next_token: NotRequired[str]
