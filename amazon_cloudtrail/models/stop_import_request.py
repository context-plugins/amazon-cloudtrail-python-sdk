from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopImportRequest(SdkBaseModel):
    import_id: str = Field(alias="ImportId")
    """The ID of the import."""


class StopImportRequestDict(TypedDict):
    import_id: str
