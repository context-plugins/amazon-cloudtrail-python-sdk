from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_configuration import AggregationConfiguration, AggregationConfigurationDict
from .context_key_selector import ContextKeySelector, ContextKeySelectorDict
from .enums.max_event_size import MaxEventSizeOrStr


class GetEventConfigurationResponse(SdkBaseModel):
    trail_arn: Optional[str] = Field(default=UNSET, alias="TrailARN")
    """The Amazon Resource Name (ARN) of the trail for which the event configuration settings are returned."""

    event_data_store_arn: Optional[str] = Field(default=UNSET, alias="EventDataStoreArn")
    """The Amazon Resource Name (ARN) or ID suffix of the ARN of the event data store for which the event configuration
    settings are returned."""

    max_event_size: Optional[MaxEventSizeOrStr] = Field(default=UNSET, alias="MaxEventSize")
    """The maximum allowed size for events stored in the specified event data store."""

    context_key_selectors: Optional[list[ContextKeySelector]] = Field(default=UNSET, alias="ContextKeySelectors")
    """The list of context key selectors that are configured for the event data store."""

    aggregation_configurations: Optional[list[AggregationConfiguration]] = Field(
        default=UNSET, alias="AggregationConfigurations"
    )
    """The list of aggregation configurations that are configured for the trail."""


class GetEventConfigurationResponseDict(TypedDict):
    trail_arn: NotRequired[str]
    event_data_store_arn: NotRequired[str]
    max_event_size: NotRequired[MaxEventSizeOrStr]
    context_key_selectors: NotRequired[list[ContextKeySelectorDict]]
    aggregation_configurations: NotRequired[list[AggregationConfigurationDict]]
