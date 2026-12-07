from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountRegisteredExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Brief description of the exception returned by the request."""


class AccountRegisteredExceptionErrorDict(TypedDict):
    message: NotRequired[str]
