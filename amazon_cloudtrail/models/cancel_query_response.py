from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_status_aws_cloud_trail_query_api import QueryStatusAwsCloudTrailQueryApiOrStr


class CancelQueryResponse(SdkBaseModel):
    query_id: str = Field(alias="QueryId")
    """The ID of the canceled query."""

    query_status: QueryStatusAwsCloudTrailQueryApiOrStr = Field(alias="QueryStatus")
    """Shows the status of a query after a CancelQuery request. Typically, the values shown are either RUNNING or
    CANCELLED."""

    event_data_store_owner_account_id: Optional[str] = Field(default=UNSET, alias="EventDataStoreOwnerAccountId")
    """The account ID of the event data store owner."""


class CancelQueryResponseDict(TypedDict):
    query_id: str
    query_status: QueryStatusAwsCloudTrailQueryApiOrStr
    event_data_store_owner_account_id: NotRequired[str]
