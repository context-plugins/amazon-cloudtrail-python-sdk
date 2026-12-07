from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.import_status import ImportStatusOrStr
from .import_source import ImportSource, ImportSourceDict
from .import_statistics import ImportStatistics, ImportStatisticsDict


class GetImportResponse(SdkBaseModel):
    import_id: Optional[str] = Field(default=UNSET, alias="ImportId")
    """The ID of the import."""

    destinations: Optional[list[str]] = Field(default=UNSET, alias="Destinations")
    """The ARN of the destination event data store."""

    import_source: Optional[ImportSource] = Field(default=UNSET, alias="ImportSource")
    start_event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartEventTime")
    """Used with EndEventTime to bound a StartImport request, and limit imported trail events to only those events
    logged within a specified time period."""

    end_event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndEventTime")
    """Used with StartEventTime to bound a StartImport request, and limit imported trail events to only those events
    logged within a specified time period."""

    import_status: Optional[ImportStatusOrStr] = Field(default=UNSET, alias="ImportStatus")
    """The status of the import."""

    created_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTimestamp")
    """The timestamp of the import's creation."""

    updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedTimestamp")
    """The timestamp of when the import was updated."""

    import_statistics: Optional[ImportStatistics] = Field(default=UNSET, alias="ImportStatistics")


class GetImportResponseDict(TypedDict):
    import_id: NotRequired[str]
    destinations: NotRequired[list[str]]
    import_source: NotRequired[ImportSourceDict]
    start_event_time: NotRequired[RFC3339DateTime]
    end_event_time: NotRequired[RFC3339DateTime]
    import_status: NotRequired[ImportStatusOrStr]
    created_timestamp: NotRequired[RFC3339DateTime]
    updated_timestamp: NotRequired[RFC3339DateTime]
    import_statistics: NotRequired[ImportStatisticsDict]
