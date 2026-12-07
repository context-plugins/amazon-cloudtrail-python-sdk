from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResultErrorEntry(SdkBaseModel):
    id: str
    """The original event ID from the source event that could not be ingested by CloudTrail."""

    error_code: str = Field(alias="errorCode")
    """The error code for events that could not be ingested by CloudTrail. Possible error codes include: FieldTooLong,
    FieldNotFound, InvalidChecksum, InvalidData, InvalidRecipient, InvalidEventSource, AccountNotSubscribed, Throttling,
    and InternalFailure."""

    error_message: str = Field(alias="errorMessage")
    """The message that describes the error for events that could not be ingested by CloudTrail."""


class ResultErrorEntryDict(TypedDict):
    id: str
    error_code: str
    error_message: str
