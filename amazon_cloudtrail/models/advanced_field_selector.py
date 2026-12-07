from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdvancedFieldSelector(SdkBaseModel):
    field: str = Field(alias="Field")
    """A field in a CloudTrail event record on which to filter events to be logged. For event data stores for CloudTrail
    Insights events, Config configuration items, Audit Manager evidence, or events outside of Amazon Web Services, the
    field is used only for selecting events as filtering is not supported. For more information, see
    AdvancedFieldSelector in the CloudTrail API Reference. Selectors don't support the use of wildcards like * . To
    match multiple values with a single condition, you may use StartsWith, EndsWith, NotStartsWith, or NotEndsWith to
    explicitly match the beginning or end of the eve"""

    equals: Optional[list[str]] = Field(default=UNSET, alias="Equals")
    """An operator that includes events that match the exact value of the event record field specified as the value of
    Field. This is the only valid operator that you can use with the readOnly, eventCategory, and resources.type
    fields."""

    starts_with: Optional[list[str]] = Field(default=UNSET, alias="StartsWith")
    """An operator that includes events that match the first few characters of the event record field specified as the
    value of Field."""

    ends_with: Optional[list[str]] = Field(default=UNSET, alias="EndsWith")
    """An operator that includes events that match the last few characters of the event record field specified as the
    value of Field."""

    not_equals: Optional[list[str]] = Field(default=UNSET, alias="NotEquals")
    """An operator that excludes events that match the exact value of the event record field specified as the value of
    Field."""

    not_starts_with: Optional[list[str]] = Field(default=UNSET, alias="NotStartsWith")
    """An operator that excludes events that match the first few characters of the event record field specified as the
    value of Field."""

    not_ends_with: Optional[list[str]] = Field(default=UNSET, alias="NotEndsWith")
    """An operator that excludes events that match the last few characters of the event record field specified as the
    value of Field."""


class AdvancedFieldSelectorDict(TypedDict):
    field: str
    equals: NotRequired[list[str]]
    starts_with: NotRequired[list[str]]
    ends_with: NotRequired[list[str]]
    not_equals: NotRequired[list[str]]
    not_starts_with: NotRequired[list[str]]
    not_ends_with: NotRequired[list[str]]
