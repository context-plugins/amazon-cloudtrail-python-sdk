from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RegisterOrganizationDelegatedAdminRequest(SdkBaseModel):
    member_account_id: str = Field(alias="MemberAccountId")
    """An organization member account ID that you want to designate as a delegated administrator."""


class RegisterOrganizationDelegatedAdminRequestDict(TypedDict):
    member_account_id: str
