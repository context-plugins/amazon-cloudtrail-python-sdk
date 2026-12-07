from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_key import PublicKey, PublicKeyDict


class ListPublicKeysResponse(SdkBaseModel):
    public_key_list: Optional[list[PublicKey]] = Field(default=UNSET, alias="PublicKeyList")
    """Contains an array of PublicKey objects. The returned public keys may have validity time ranges that overlap."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Reserved for future use."""


class ListPublicKeysResponseDict(TypedDict):
    public_key_list: NotRequired[list[PublicKeyDict]]
    next_token: NotRequired[str]
