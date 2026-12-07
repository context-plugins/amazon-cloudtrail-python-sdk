from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartQueryRequest(SdkBaseModel):
    query_statement: Optional[str] = Field(default=UNSET, alias="QueryStatement")
    """The SQL code of your query."""

    delivery_s3_uri: Optional[str] = Field(default=UNSET, alias="DeliveryS3Uri")
    """The URI for the S3 bucket where CloudTrail delivers the query results."""

    query_alias: Optional[str] = Field(default=UNSET, alias="QueryAlias")
    """The alias that identifies a query template."""

    query_parameters: Optional[list[str]] = Field(default=UNSET, alias="QueryParameters")
    """The query parameters for the specified QueryAlias."""

    event_data_store_owner_account_id: Optional[str] = Field(default=UNSET, alias="EventDataStoreOwnerAccountId")
    """The account ID of the event data store owner."""


class StartQueryRequestDict(TypedDict):
    query_statement: NotRequired[str]
    delivery_s3_uri: NotRequired[str]
    query_alias: NotRequired[str]
    query_parameters: NotRequired[list[str]]
    event_data_store_owner_account_id: NotRequired[str]
