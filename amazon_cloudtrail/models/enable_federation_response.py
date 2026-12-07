from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.federation_status_aws_cloud_trail_operations_api import FederationStatusAwsCloudTrailOperationsApiOrStr


class EnableFederationResponse(SdkBaseModel):
    event_data_store_arn: Optional[str] = Field(default=UNSET, alias="EventDataStoreArn")
    """The ARN of the event data store for which you enabled Lake query federation."""

    federation_status: Optional[FederationStatusAwsCloudTrailOperationsApiOrStr] = Field(
        default=UNSET, alias="FederationStatus"
    )
    """The federation status."""

    federation_role_arn: Optional[str] = Field(default=UNSET, alias="FederationRoleArn")
    """The ARN of the federation role."""


class EnableFederationResponseDict(TypedDict):
    event_data_store_arn: NotRequired[str]
    federation_status: NotRequired[FederationStatusAwsCloudTrailOperationsApiOrStr]
    federation_role_arn: NotRequired[str]
