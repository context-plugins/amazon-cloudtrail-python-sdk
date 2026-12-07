from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_tmprsn import TypeVariantTmprsnOrStr


class DashboardDetail(SdkBaseModel):
    dashboard_arn: Optional[str] = Field(default=UNSET, alias="DashboardArn")
    """The ARN for the dashboard."""

    type_: Optional[TypeVariantTmprsnOrStr] = Field(default=UNSET, alias="Type")
    """The type of dashboard."""


class DashboardDetailDict(TypedDict):
    dashboard_arn: NotRequired[str]
    type_: NotRequired[TypeVariantTmprsnOrStr]
