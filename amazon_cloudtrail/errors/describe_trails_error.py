from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTrailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTrailsError:
    def map(self, status_code: int, content: bytes) -> DescribeTrailsErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_trails_error_mapper: Final[ErrorMapper[DescribeTrailsErrorBody]] = _DescribeTrailsError()
