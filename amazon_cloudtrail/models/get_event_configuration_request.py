from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetEventConfigurationRequest(SdkBaseModel):
    trail_name: Optional[str] = Field(default=UNSET, alias="TrailName")
    """The name of the trail for which you want to retrieve event configuration settings."""

    event_data_store: Optional[str] = Field(default=UNSET, alias="EventDataStore")
    """The Amazon Resource Name (ARN) or ID suffix of the ARN of the event data store for which you want to retrieve
    event configuration settings."""


class GetEventConfigurationRequestDict(TypedDict):
    trail_name: NotRequired[str]
    event_data_store: NotRequired[str]
