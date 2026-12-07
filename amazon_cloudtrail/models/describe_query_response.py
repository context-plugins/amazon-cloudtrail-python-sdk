from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delivery_status import DeliveryStatusOrStr
from .enums.query_status_describe_query_response import QueryStatusDescribeQueryResponseOrStr
from .query_statistics_for_describe_query import QueryStatisticsForDescribeQuery, QueryStatisticsForDescribeQueryDict


class DescribeQueryResponse(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """The ID of the query."""

    query_string: Optional[str] = Field(default=UNSET, alias="QueryString")
    """The SQL code of a query."""

    query_status: Optional[QueryStatusDescribeQueryResponseOrStr] = Field(default=UNSET, alias="QueryStatus")
    """The status of a query. Values for QueryStatus include QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or
    CANCELLED"""

    query_statistics: Optional[QueryStatisticsForDescribeQuery] = Field(default=UNSET, alias="QueryStatistics")
    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message returned if a query failed."""

    delivery_s3_uri: Optional[str] = Field(default=UNSET, alias="DeliveryS3Uri")
    """The URI for the S3 bucket where CloudTrail delivered query results, if applicable."""

    delivery_status: Optional[DeliveryStatusOrStr] = Field(default=UNSET, alias="DeliveryStatus")
    """The delivery status."""

    prompt: Optional[str] = Field(default=UNSET, alias="Prompt")
    """The prompt used for a generated query. For information about generated queries, see Create CloudTrail Lake
    queries from natural language prompts in the CloudTrail user guide."""

    event_data_store_owner_account_id: Optional[str] = Field(default=UNSET, alias="EventDataStoreOwnerAccountId")
    """The account ID of the event data store owner."""


class DescribeQueryResponseDict(TypedDict):
    query_id: NotRequired[str]
    query_string: NotRequired[str]
    query_status: NotRequired[QueryStatusDescribeQueryResponseOrStr]
    query_statistics: NotRequired[QueryStatisticsForDescribeQueryDict]
    error_message: NotRequired[str]
    delivery_s3_uri: NotRequired[str]
    delivery_status: NotRequired[DeliveryStatusOrStr]
    prompt: NotRequired[str]
    event_data_store_owner_account_id: NotRequired[str]
