from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PartitionKey(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the partition key."""

    type_: str = Field(alias="Type")
    """The data type of the partition key. For example, bigint or string."""


class PartitionKeyDict(TypedDict):
    name: str
    type_: str
