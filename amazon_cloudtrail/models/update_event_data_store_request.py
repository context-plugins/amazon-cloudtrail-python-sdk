from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_event_selector import AdvancedEventSelector, AdvancedEventSelectorDict
from .enums.billing_mode_update_event_data_store_request import BillingModeUpdateEventDataStoreRequestOrStr


class UpdateEventDataStoreRequest(SdkBaseModel):
    event_data_store: str = Field(alias="EventDataStore")
    """The ARN (or the ID suffix of the ARN) of the event data store that you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The event data store name."""

    advanced_event_selectors: Optional[list[AdvancedEventSelector]] = Field(
        default=UNSET, alias="AdvancedEventSelectors"
    )
    """The advanced event selectors used to select events for the event data store. You can configure up to five
    advanced event selectors for each event data store."""

    multi_region_enabled: Optional[bool] = Field(default=UNSET, alias="MultiRegionEnabled")
    """Specifies whether an event data store collects events from all Regions, or only from the Region in which it was
    created."""

    organization_enabled: Optional[bool] = Field(default=UNSET, alias="OrganizationEnabled")
    """Specifies whether an event data store collects events logged for an organization in Organizations. Only the
    management account for the organization can convert an organization event data store to a non-organization event
    data store, or convert a non-organization event data store to an organization event data store."""

    retention_period: Optional[int] = Field(default=UNSET, alias="RetentionPeriod")
    """The retention period of the event data store, in days. If BillingMode is set to EXTENDABLE_RETENTION_PRICING, you
    can set a retention period of up to 3653 days, the equivalent of 10 years. If BillingMode is set to
    FIXED_RETENTION_PRICING, you can set a retention period of up to 2557 days, the equivalent of seven years.
    CloudTrail Lake determines whether to retain an event by checking if the eventTime of the event is within the
    specified retention period. For example, if you set a retention period of 90 days, CloudTrail will remove events
    when the eventTime is older than 90 days. If you decreas"""

    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Indicates that termination protection is enabled and the event data store cannot be automatically deleted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Specifies the KMS key ID to use to encrypt the events delivered by CloudTrail. The value can be an alias name
    prefixed by alias/, a fully specified ARN to an alias, a fully specified ARN to a key, or a globally unique
    identifier. Disabling or deleting the KMS key, or removing CloudTrail permissions on the key, prevents CloudTrail
    from logging events to the event data store, and prevents users from querying the data in the event data store that
    was encrypted with the key. After you associate an event data store with a KMS key, the KMS key cannot be removed or
    changed. Before you disable or dele"""

    billing_mode: Optional[BillingModeUpdateEventDataStoreRequestOrStr] = Field(default=UNSET, alias="BillingMode")
    """You can't change the billing mode from EXTENDABLE_RETENTION_PRICING to FIXED_RETENTION_PRICING. If BillingMode is
    set to EXTENDABLE_RETENTION_PRICING and you want to use FIXED_RETENTION_PRICING instead, you'll need to stop
    ingestion on the event data store and create a new event data store that uses FIXED_RETENTION_PRICING. The billing
    mode for the event data store determines the cost for ingesting events and the default and maximum retention period
    for the event data store. The following are the possible values: EXTENDABLE_RETENTION_PRICING - This billing mode is
    generally recommended if you"""


class UpdateEventDataStoreRequestDict(TypedDict):
    event_data_store: str
    name: NotRequired[str]
    advanced_event_selectors: NotRequired[list[AdvancedEventSelectorDict]]
    multi_region_enabled: NotRequired[bool]
    organization_enabled: NotRequired[bool]
    retention_period: NotRequired[int]
    termination_protection_enabled: NotRequired[bool]
    kms_key_id: NotRequired[str]
    billing_mode: NotRequired[BillingModeUpdateEventDataStoreRequestOrStr]
