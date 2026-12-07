from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountHasOngoingImportExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Brief description of the exception returned by the request."""


class AccountHasOngoingImportExceptionErrorDict(TypedDict):
    message: NotRequired[str]
