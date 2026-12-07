from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.template import TemplateOrStr


class AggregationConfiguration(SdkBaseModel):
    templates: list[TemplateOrStr] = Field(alias="Templates")
    """A list of aggregation templates that can be used to configure event aggregation."""

    event_category: Literal["Data"] = Field(default="Data", alias="EventCategory")
    """Specifies the event category for which aggregation should be performed."""


class AggregationConfigurationDict(TypedDict):
    templates: list[TemplateOrStr]
    event_category: Literal["Data"]
