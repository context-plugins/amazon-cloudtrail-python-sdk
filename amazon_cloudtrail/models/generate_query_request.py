from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GenerateQueryRequest(SdkBaseModel):
    event_data_stores: list[str] = Field(alias="EventDataStores")
    """The ARN (or ID suffix of the ARN) of the event data store that you want to query. You can only specify one event
    data store."""

    prompt: str = Field(alias="Prompt")
    """The prompt that you want to use to generate the query. The prompt must be in English. For example prompts, see
    Example prompts in the CloudTrail user guide."""


class GenerateQueryRequestDict(TypedDict):
    event_data_stores: list[str]
    prompt: str
