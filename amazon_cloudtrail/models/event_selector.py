from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_resource import DataResource, DataResourceDict
from .enums.read_write_type import ReadWriteTypeOrStr


class EventSelector(SdkBaseModel):
    read_write_type: Optional[ReadWriteTypeOrStr] = Field(default=UNSET, alias="ReadWriteType")
    """Specify if you want your trail to log read-only events, write-only events, or all. For example, the EC2
    GetConsoleOutput is a read-only API operation and RunInstances is a write-only API operation. By default, the value
    is All."""

    include_management_events: Optional[bool] = Field(default=UNSET, alias="IncludeManagementEvents")
    """Specify if you want your event selector to include management events for your trail. For more information, see
    Management Events in the CloudTrail User Guide. By default, the value is true. The first copy of management events
    is free. You are charged for additional copies of management events that you are logging on any subsequent trail in
    the same Region. For more information about CloudTrail pricing, see CloudTrail Pricing."""

    data_resources: Optional[list[DataResource]] = Field(default=UNSET, alias="DataResources")
    """CloudTrail supports data event logging for Amazon S3 objects in standard S3 buckets, Lambda functions, and Amazon
    DynamoDB tables with basic event selectors. You can specify up to 250 resources for an individual event selector,
    but the total number of data resources cannot exceed 250 across all event selectors in a trail. This limit does not
    apply if you configure resource logging for all data events. For more information, see Data Events and Limits in
    CloudTrail in the CloudTrail User Guide. To log data events for all other resource types including objects stored in
    directory buckets, you mus"""

    exclude_management_event_sources: Optional[list[str]] = Field(default=UNSET, alias="ExcludeManagementEventSources")
    """An optional list of service event sources from which you do not want management events to be logged on your
    trail. In this release, the list can be empty (disables the filter), or it can filter out Key Management Service or
    Amazon RDS Data API events by containing kms.amazonaws.com or rdsdata.amazonaws.com. By default,
    ExcludeManagementEventSources is empty, and KMS and Amazon RDS Data API events are logged to your trail. You can
    exclude management event sources only in Regions that support the event source."""


class EventSelectorDict(TypedDict):
    read_write_type: NotRequired[ReadWriteTypeOrStr]
    include_management_events: NotRequired[bool]
    data_resources: NotRequired[list[DataResourceDict]]
    exclude_management_event_sources: NotRequired[list[str]]
