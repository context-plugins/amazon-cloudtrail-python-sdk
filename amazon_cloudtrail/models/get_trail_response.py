from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trail import Trail, TrailDict


class GetTrailResponse(SdkBaseModel):
    trail: Optional[Trail] = Field(default=UNSET, alias="Trail")


class GetTrailResponseDict(TypedDict):
    trail: NotRequired[TrailDict]
