from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_cloud_trail_operations_api import StatusAwsCloudTrailOperationsApiOrStr


class ImportFailureListItem(SdkBaseModel):
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The location of the failure in the S3 bucket."""

    status: Optional[StatusAwsCloudTrailOperationsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the import."""

    error_type: Optional[str] = Field(default=UNSET, alias="ErrorType")
    """The type of import error."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """Provides the reason the import failed."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """When the import was last updated."""


class ImportFailureListItemDict(TypedDict):
    location: NotRequired[str]
    status: NotRequired[StatusAwsCloudTrailOperationsApiOrStr]
    error_type: NotRequired[str]
    error_message: NotRequired[str]
    last_updated_time: NotRequired[RFC3339DateTime]
