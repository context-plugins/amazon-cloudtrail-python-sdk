from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrailInfo(SdkBaseModel):
    trail_arn: Optional[str] = Field(default=UNSET, alias="TrailARN")
    """The ARN of a trail."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a trail."""

    home_region: Optional[str] = Field(default=UNSET, alias="HomeRegion")
    """The Amazon Web Services Region in which a trail was created."""


class TrailInfoDict(TypedDict):
    trail_arn: NotRequired[str]
    name: NotRequired[str]
    home_region: NotRequired[str]
