from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .advanced_event_selector import AdvancedEventSelector, AdvancedEventSelectorDict
from .enums.billing_mode_variant_frcsmb import BillingModeVariantFrcsmbOrStr
from .enums.status_restore_event_data_store_response import StatusRestoreEventDataStoreResponseOrStr


class RestoreEventDataStoreResponse(SdkBaseModel):
    event_data_store_arn: Optional[str] = Field(default=UNSET, alias="EventDataStoreArn")
    """The event data store ARN."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event data store."""

    status: Optional[StatusRestoreEventDataStoreResponseOrStr] = Field(default=UNSET, alias="Status")
    """The status of the event data store."""

    advanced_event_selectors: Optional[list[AdvancedEventSelector]] = Field(
        default=UNSET, alias="AdvancedEventSelectors"
    )
    """The advanced event selectors that were used to select events."""

    multi_region_enabled: Optional[bool] = Field(default=UNSET, alias="MultiRegionEnabled")
    """Indicates whether the event data store is collecting events from all Regions, or only from the Region in which
    the event data store was created."""

    organization_enabled: Optional[bool] = Field(default=UNSET, alias="OrganizationEnabled")
    """Indicates whether an event data store is collecting logged events for an organization in Organizations."""

    retention_period: Optional[int] = Field(default=UNSET, alias="RetentionPeriod")
    """The retention period, in days."""

    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Indicates that termination protection is enabled and the event data store cannot be automatically deleted."""

    created_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTimestamp")
    """The timestamp of an event data store's creation."""

    updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedTimestamp")
    """The timestamp that shows when an event data store was updated, if applicable. UpdatedTimestamp is always either
    the same or newer than the time shown in CreatedTimestamp."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Specifies the KMS key ID that encrypts the events delivered by CloudTrail. The value is a fully specified ARN to
    a KMS key in the following format. arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012"""

    billing_mode: Optional[BillingModeVariantFrcsmbOrStr] = Field(default=UNSET, alias="BillingMode")
    """The billing mode for the event data store."""


class RestoreEventDataStoreResponseDict(TypedDict):
    event_data_store_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusRestoreEventDataStoreResponseOrStr]
    advanced_event_selectors: NotRequired[list[AdvancedEventSelectorDict]]
    multi_region_enabled: NotRequired[bool]
    organization_enabled: NotRequired[bool]
    retention_period: NotRequired[int]
    termination_protection_enabled: NotRequired[bool]
    created_timestamp: NotRequired[RFC3339DateTime]
    updated_timestamp: NotRequired[RFC3339DateTime]
    kms_key_id: NotRequired[str]
    billing_mode: NotRequired[BillingModeVariantFrcsmbOrStr]
