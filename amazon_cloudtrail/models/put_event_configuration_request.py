from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_configuration import AggregationConfiguration, AggregationConfigurationDict
from .context_key_selector import ContextKeySelector, ContextKeySelectorDict
from .enums.max_event_size_put_event_configuration_request import MaxEventSizePutEventConfigurationRequestOrStr


class PutEventConfigurationRequest(SdkBaseModel):
    trail_name: Optional[str] = Field(default=UNSET, alias="TrailName")
    """The name of the trail for which you want to update event configuration settings."""

    event_data_store: Optional[str] = Field(default=UNSET, alias="EventDataStore")
    """The Amazon Resource Name (ARN) or ID suffix of the ARN of the event data store for which event configuration
    settings are updated."""

    max_event_size: Optional[MaxEventSizePutEventConfigurationRequestOrStr] = Field(default=UNSET, alias="MaxEventSize")
    """The maximum allowed size for events to be stored in the specified event data store. If you are using context key
    selectors, MaxEventSize must be set to Large."""

    context_key_selectors: Optional[list[ContextKeySelector]] = Field(default=UNSET, alias="ContextKeySelectors")
    """A list of context key selectors that will be included to provide enriched event data."""

    aggregation_configurations: Optional[list[AggregationConfiguration]] = Field(
        default=UNSET, alias="AggregationConfigurations"
    )
    """The list of aggregation configurations that you want to configure for the trail."""


class PutEventConfigurationRequestDict(TypedDict):
    trail_name: NotRequired[str]
    event_data_store: NotRequired[str]
    max_event_size: NotRequired[MaxEventSizePutEventConfigurationRequestOrStr]
    context_key_selectors: NotRequired[list[ContextKeySelectorDict]]
    aggregation_configurations: NotRequired[list[AggregationConfigurationDict]]
