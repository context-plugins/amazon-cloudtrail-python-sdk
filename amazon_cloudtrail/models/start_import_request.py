from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .import_source import ImportSource, ImportSourceDict


class StartImportRequest(SdkBaseModel):
    destinations: Optional[list[str]] = Field(default=UNSET, alias="Destinations")
    """The ARN of the destination event data store. Use this parameter for a new import."""

    import_source: Optional[ImportSource] = Field(default=UNSET, alias="ImportSource")
    start_event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartEventTime")
    """Use with EndEventTime to bound a StartImport request, and limit imported trail events to only those events logged
    within a specified time period. When you specify a time range, CloudTrail checks the prefix and log file names to
    verify the names contain a date between the specified StartEventTime and EndEventTime before attempting to import
    events."""

    end_event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndEventTime")
    """Use with StartEventTime to bound a StartImport request, and limit imported trail events to only those events
    logged within a specified time period. When you specify a time range, CloudTrail checks the prefix and log file
    names to verify the names contain a date between the specified StartEventTime and EndEventTime before attempting to
    import events."""

    import_id: Optional[str] = Field(default=UNSET, alias="ImportId")
    """The ID of the import. Use this parameter when you are retrying an import."""


class StartImportRequestDict(TypedDict):
    destinations: NotRequired[list[str]]
    import_source: NotRequired[ImportSourceDict]
    start_event_time: NotRequired[RFC3339DateTime]
    end_event_time: NotRequired[RFC3339DateTime]
    import_id: NotRequired[str]
