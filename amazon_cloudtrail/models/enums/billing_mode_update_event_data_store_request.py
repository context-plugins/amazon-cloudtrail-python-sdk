from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingModeUpdateEventDataStoreRequest(str, Enum):
    """You can't change the billing mode from EXTENDABLE_RETENTION_PRICING to FIXED_RETENTION_PRICING. If BillingMode is
    set to EXTENDABLE_RETENTION_PRICING and you want to use FIXED_RETENTION_PRICING instead, you'll need to stop
    ingestion on the event data store and create a new event data store that uses FIXED_RETENTION_PRICING. The billing
    mode for the event data store determines the cost for ingesting events and the default and maximum retention period
    for the event data store. The following are the possible values: EXTENDABLE_RETENTION_PRICING - This billing mode is
    generally recommended if you"""

    EXTENDABLE_RETENTION_PRICING = "EXTENDABLE_RETENTION_PRICING"
    FIXED_RETENTION_PRICING = "FIXED_RETENTION_PRICING"

    __str__ = str.__str__


BillingModeUpdateEventDataStoreRequestOrStr: TypeAlias = Annotated[
    BillingModeUpdateEventDataStoreRequest | str, open_enum_validator(BillingModeUpdateEventDataStoreRequest)
]
