from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingModeVariantFrcsmb(str, Enum):
    """The billing mode for the event data store."""

    EXTENDABLE_RETENTION_PRICING = "EXTENDABLE_RETENTION_PRICING"
    FIXED_RETENTION_PRICING = "FIXED_RETENTION_PRICING"

    __str__ = str.__str__


BillingModeVariantFrcsmbOrStr: TypeAlias = Annotated[
    BillingModeVariantFrcsmb | str, open_enum_validator(BillingModeVariantFrcsmb)
]
