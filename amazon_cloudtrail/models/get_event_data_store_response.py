from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .advanced_event_selector import AdvancedEventSelector, AdvancedEventSelectorDict
from .enums.billing_mode_variant_frcsmb import BillingModeVariantFrcsmbOrStr
from .enums.federation_status import FederationStatusOrStr
from .enums.status_variant_rnmrbt import StatusVariantRnmrbtOrStr
from .partition_key import PartitionKey, PartitionKeyDict


class GetEventDataStoreResponse(SdkBaseModel):
    event_data_store_arn: Optional[str] = Field(default=UNSET, alias="EventDataStoreArn")
    """The event data store Amazon Resource Number (ARN)."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event data store."""

    status: Optional[StatusVariantRnmrbtOrStr] = Field(default=UNSET, alias="Status")
    """The status of an event data store."""

    advanced_event_selectors: Optional[list[AdvancedEventSelector]] = Field(
        default=UNSET, alias="AdvancedEventSelectors"
    )
    """The advanced event selectors used to select events for the data store."""

    multi_region_enabled: Optional[bool] = Field(default=UNSET, alias="MultiRegionEnabled")
    """Indicates whether the event data store includes events from all Regions, or only from the Region in which it was
    created."""

    organization_enabled: Optional[bool] = Field(default=UNSET, alias="OrganizationEnabled")
    """Indicates whether an event data store is collecting logged events for an organization in Organizations."""

    retention_period: Optional[int] = Field(default=UNSET, alias="RetentionPeriod")
    """The retention period of the event data store, in days."""

    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Indicates that termination protection is enabled."""

    created_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTimestamp")
    """The timestamp of the event data store's creation."""

    updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedTimestamp")
    """Shows the time that an event data store was updated, if applicable. UpdatedTimestamp is always either the same or
    newer than the time shown in CreatedTimestamp."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Specifies the KMS key ID that encrypts the events delivered by CloudTrail. The value is a fully specified ARN to
    a KMS key in the following format. arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012"""

    billing_mode: Optional[BillingModeVariantFrcsmbOrStr] = Field(default=UNSET, alias="BillingMode")
    """The billing mode for the event data store."""

    federation_status: Optional[FederationStatusOrStr] = Field(default=UNSET, alias="FederationStatus")
    """Indicates the Lake query federation status. The status is ENABLED if Lake query federation is enabled, or
    DISABLED if Lake query federation is disabled. You cannot delete an event data store if the FederationStatus is
    ENABLED."""

    federation_role_arn: Optional[str] = Field(default=UNSET, alias="FederationRoleArn")
    """If Lake query federation is enabled, provides the ARN of the federation role used to access the resources for the
    federated event data store."""

    partition_keys: Optional[list[PartitionKey]] = Field(default=UNSET, alias="PartitionKeys")
    """The partition keys for the event data store. To improve query performance and efficiency, CloudTrail Lake
    organizes event data into partitions based on values derived from partition keys."""


class GetEventDataStoreResponseDict(TypedDict):
    event_data_store_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusVariantRnmrbtOrStr]
    advanced_event_selectors: NotRequired[list[AdvancedEventSelectorDict]]
    multi_region_enabled: NotRequired[bool]
    organization_enabled: NotRequired[bool]
    retention_period: NotRequired[int]
    termination_protection_enabled: NotRequired[bool]
    created_timestamp: NotRequired[RFC3339DateTime]
    updated_timestamp: NotRequired[RFC3339DateTime]
    kms_key_id: NotRequired[str]
    billing_mode: NotRequired[BillingModeVariantFrcsmbOrStr]
    federation_status: NotRequired[FederationStatusOrStr]
    federation_role_arn: NotRequired[str]
    partition_keys: NotRequired[list[PartitionKeyDict]]
