from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OperationNotPermittedExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Brief description of the exception returned by the request."""


class OperationNotPermittedExceptionErrorDict(TypedDict):
    message: NotRequired[str]
