from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenerateQueryResponse(SdkBaseModel):
    query_statement: Optional[str] = Field(default=UNSET, alias="QueryStatement")
    """The SQL query statement generated from the prompt."""

    query_alias: Optional[str] = Field(default=UNSET, alias="QueryAlias")
    """An alias that identifies the prompt. When you run the StartQuery operation, you can pass in either the QueryAlias
    or QueryStatement parameter."""

    event_data_store_owner_account_id: Optional[str] = Field(default=UNSET, alias="EventDataStoreOwnerAccountId")
    """The account ID of the event data store owner."""


class GenerateQueryResponseDict(TypedDict):
    query_statement: NotRequired[str]
    query_alias: NotRequired[str]
    event_data_store_owner_account_id: NotRequired[str]
