from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.channel_insufficient_permission import ChannelInsufficientPermission

PutAuditEventsErrorBody: TypeAlias = ChannelInsufficientPermission | RawError


@dataclass(frozen=True, slots=True)
class _PutAuditEventsError:
    def map(self, status_code: int, content: bytes) -> PutAuditEventsErrorBody:
        match status_code:
            case 400:
                return decode_json[ChannelInsufficientPermission](content)
            case _:
                return RawError(status_code, content)


put_audit_events_error_mapper: Final[ErrorMapper[PutAuditEventsErrorBody]] = _PutAuditEventsError()
