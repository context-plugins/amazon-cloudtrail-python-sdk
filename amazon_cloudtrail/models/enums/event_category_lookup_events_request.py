from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventCategoryLookupEventsRequest(str, Enum):
    """Specifies the event category. If you do not specify an event category, events of the category are not returned in
    the response. For example, if you do not specify insight as the value of EventCategory, no Insights events are
    returned."""

    INSIGHT = "insight"

    __str__ = str.__str__


EventCategoryLookupEventsRequestOrStr: TypeAlias = Annotated[
    EventCategoryLookupEventsRequest | str, open_enum_validator(EventCategoryLookupEventsRequest)
]
