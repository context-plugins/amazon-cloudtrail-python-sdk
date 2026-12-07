from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeQueryError:
    def map(self, status_code: int, content: bytes) -> DescribeQueryErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_query_error_mapper: Final[ErrorMapper[DescribeQueryErrorBody]] = _DescribeQueryError()
