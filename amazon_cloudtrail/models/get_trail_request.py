from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTrailRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name or the Amazon Resource Name (ARN) of the trail for which you want to retrieve settings information."""


class GetTrailRequestDict(TypedDict):
    name: str
