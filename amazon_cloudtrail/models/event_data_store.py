from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .advanced_event_selector import AdvancedEventSelector, AdvancedEventSelectorDict
from .enums.status_variant_rnmrbt import StatusVariantRnmrbtOrStr


class EventDataStore(SdkBaseModel):
    event_data_store_arn: Optional[str] = Field(default=UNSET, alias="EventDataStoreArn")
    """The ARN of the event data store."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event data store."""

    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Indicates whether the event data store is protected from termination."""

    status: Optional[StatusVariantRnmrbtOrStr] = Field(default=UNSET, alias="Status")
    """The status of an event data store."""

    advanced_event_selectors: Optional[list[AdvancedEventSelector]] = Field(
        default=UNSET, alias="AdvancedEventSelectors"
    )
    """The advanced event selectors that were used to select events for the data store."""

    multi_region_enabled: Optional[bool] = Field(default=UNSET, alias="MultiRegionEnabled")
    """Indicates whether the event data store includes events from all Regions, or only from the Region in which it was
    created."""

    organization_enabled: Optional[bool] = Field(default=UNSET, alias="OrganizationEnabled")
    """Indicates that an event data store is collecting logged events for an organization."""

    retention_period: Optional[int] = Field(default=UNSET, alias="RetentionPeriod")
    """The retention period, in days."""

    created_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTimestamp")
    """The timestamp of the event data store's creation."""

    updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedTimestamp")
    """The timestamp showing when an event data store was updated, if applicable. UpdatedTimestamp is always either the
    same or newer than the time shown in CreatedTimestamp."""


class EventDataStoreDict(TypedDict):
    event_data_store_arn: NotRequired[str]
    name: NotRequired[str]
    termination_protection_enabled: NotRequired[bool]
    status: NotRequired[StatusVariantRnmrbtOrStr]
    advanced_event_selectors: NotRequired[list[AdvancedEventSelectorDict]]
    multi_region_enabled: NotRequired[bool]
    organization_enabled: NotRequired[bool]
    retention_period: NotRequired[int]
    created_timestamp: NotRequired[RFC3339DateTime]
    updated_timestamp: NotRequired[RFC3339DateTime]
