from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetImportRequest(SdkBaseModel):
    import_id: str = Field(alias="ImportId")
    """The ID for the import."""


class GetImportRequestDict(TypedDict):
    import_id: str
