from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_event_selector import AdvancedEventSelector, AdvancedEventSelectorDict
from .enums.billing_mode import BillingModeOrStr
from .tag_model import TagModel, TagModelDict


class CreateEventDataStoreRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the event data store."""

    advanced_event_selectors: Optional[list[AdvancedEventSelector]] = Field(
        default=UNSET, alias="AdvancedEventSelectors"
    )
    """The advanced event selectors to use to select the events for the data store. You can configure up to five
    advanced event selectors for each event data store. For more information about how to use advanced event selectors
    to log CloudTrail events, see Log events by using advanced event selectors in the CloudTrail User Guide. For more
    information about how to use advanced event selectors to include Config configuration items in your event data
    store, see Create an event data store for Config configuration items in the CloudTrail User Guide. For more
    information about how to use advanced event se"""

    multi_region_enabled: Optional[bool] = Field(default=UNSET, alias="MultiRegionEnabled")
    """Specifies whether the event data store includes events from all Regions, or only from the Region in which the
    event data store is created."""

    organization_enabled: Optional[bool] = Field(default=UNSET, alias="OrganizationEnabled")
    """Specifies whether an event data store collects events logged for an organization in Organizations."""

    retention_period: Optional[int] = Field(default=UNSET, alias="RetentionPeriod")
    """The retention period of the event data store, in days. If BillingMode is set to EXTENDABLE_RETENTION_PRICING, you
    can set a retention period of up to 3653 days, the equivalent of 10 years. If BillingMode is set to
    FIXED_RETENTION_PRICING, you can set a retention period of up to 2557 days, the equivalent of seven years.
    CloudTrail Lake determines whether to retain an event by checking if the eventTime of the event is within the
    specified retention period. For example, if you set a retention period of 90 days, CloudTrail will remove events
    when the eventTime is older than 90 days. If you plan to"""

    termination_protection_enabled: Optional[bool] = Field(default=UNSET, alias="TerminationProtectionEnabled")
    """Specifies whether termination protection is enabled for the event data store. If termination protection is
    enabled, you cannot delete the event data store until termination protection is disabled."""

    tags_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagsList")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Specifies the KMS key ID to use to encrypt the events delivered by CloudTrail. The value can be an alias name
    prefixed by alias/, a fully specified ARN to an alias, a fully specified ARN to a key, or a globally unique
    identifier. Disabling or deleting the KMS key, or removing CloudTrail permissions on the key, prevents CloudTrail
    from logging events to the event data store, and prevents users from querying the data in the event data store that
    was encrypted with the key. After you associate an event data store with a KMS key, the KMS key cannot be removed or
    changed. Before you disable or dele"""

    start_ingestion: Optional[bool] = Field(default=UNSET, alias="StartIngestion")
    """Specifies whether the event data store should start ingesting live events. The default is true."""

    billing_mode: Optional[BillingModeOrStr] = Field(default=UNSET, alias="BillingMode")
    """The billing mode for the event data store determines the cost for ingesting events and the default and maximum
    retention period for the event data store. The following are the possible values: EXTENDABLE_RETENTION_PRICING -
    This billing mode is generally recommended if you want a flexible retention period of up to 3653 days (about 10
    years). The default retention period for this billing mode is 366 days. FIXED_RETENTION_PRICING - This billing mode
    is recommended if you expect to ingest more than 25 TB of event data per month and need a retention period of up to
    2557 days (about 7 years). The d"""


class CreateEventDataStoreRequestDict(TypedDict):
    name: str
    advanced_event_selectors: NotRequired[list[AdvancedEventSelectorDict]]
    multi_region_enabled: NotRequired[bool]
    organization_enabled: NotRequired[bool]
    retention_period: NotRequired[int]
    termination_protection_enabled: NotRequired[bool]
    tags_list: NotRequired[list[TagModelDict]]
    kms_key_id: NotRequired[str]
    start_ingestion: NotRequired[bool]
    billing_mode: NotRequired[BillingModeOrStr]
