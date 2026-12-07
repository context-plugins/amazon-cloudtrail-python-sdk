from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeregisterOrganizationDelegatedAdminRequest(SdkBaseModel):
    delegated_admin_account_id: str = Field(alias="DelegatedAdminAccountId")
    """A delegated administrator account ID. This is a member account in an organization that is currently designated as
    a delegated administrator."""


class DeregisterOrganizationDelegatedAdminRequestDict(TypedDict):
    delegated_admin_account_id: str
