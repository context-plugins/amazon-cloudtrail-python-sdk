from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportStatistics(SdkBaseModel):
    prefixes_found: Optional[int] = Field(default=UNSET, alias="PrefixesFound")
    """The number of S3 prefixes found for the import."""

    prefixes_completed: Optional[int] = Field(default=UNSET, alias="PrefixesCompleted")
    """The number of S3 prefixes that completed import."""

    files_completed: Optional[int] = Field(default=UNSET, alias="FilesCompleted")
    """The number of log files that completed import."""

    events_completed: Optional[int] = Field(default=UNSET, alias="EventsCompleted")
    """The number of trail events imported into the event data store."""

    failed_entries: Optional[int] = Field(default=UNSET, alias="FailedEntries")
    """The number of failed entries."""


class ImportStatisticsDict(TypedDict):
    prefixes_found: NotRequired[int]
    prefixes_completed: NotRequired[int]
    files_completed: NotRequired[int]
    events_completed: NotRequired[int]
    failed_entries: NotRequired[int]
