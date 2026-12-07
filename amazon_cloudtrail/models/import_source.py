from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_import_source import S3ImportSource, S3ImportSourceDict


class ImportSource(SdkBaseModel):
    s3: S3ImportSource = Field(alias="S3")


class ImportSourceDict(TypedDict):
    s3: S3ImportSourceDict
