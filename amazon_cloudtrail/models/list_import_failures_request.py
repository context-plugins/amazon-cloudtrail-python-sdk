from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListImportFailuresRequest(SdkBaseModel):
    import_id: str = Field(alias="ImportId")
    """The ID of the import."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of failures to display on a single page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token you can use to get the next page of import failures."""


class ListImportFailuresRequestDict(TypedDict):
    import_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
