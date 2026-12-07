from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnableFederationRequest(SdkBaseModel):
    event_data_store: str = Field(alias="EventDataStore")
    """The ARN (or ID suffix of the ARN) of the event data store for which you want to enable Lake query federation."""

    federation_role_arn: str = Field(alias="FederationRoleArn")
    """The ARN of the federation role to use for the event data store. Amazon Web Services services like Lake Formation
    use this federation role to access data for the federated event data store. The federation role must exist in your
    account and provide the required minimum permissions."""


class EnableFederationRequestDict(TypedDict):
    event_data_store: str
    federation_role_arn: str
