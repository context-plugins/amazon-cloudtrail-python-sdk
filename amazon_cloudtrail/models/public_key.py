from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PublicKey(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The DER encoded public key value in PKCS#1 format."""

    validity_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidityStartTime")
    """The starting time of validity of the public key."""

    validity_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidityEndTime")
    """The ending time of validity of the public key."""

    fingerprint: Optional[str] = Field(default=UNSET, alias="Fingerprint")
    """The fingerprint of the public key."""


class PublicKeyDict(TypedDict):
    value: NotRequired[str]
    validity_start_time: NotRequired[RFC3339DateTime]
    validity_end_time: NotRequired[RFC3339DateTime]
    fingerprint: NotRequired[str]
