from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3ImportSource(SdkBaseModel):
    s3_location_uri: str = Field(alias="S3LocationUri")
    """The URI for the source S3 bucket."""

    s3_bucket_region: str = Field(alias="S3BucketRegion")
    """The Region associated with the source S3 bucket."""

    s3_bucket_access_role_arn: str = Field(alias="S3BucketAccessRoleArn")
    """The IAM ARN role used to access the source S3 bucket."""


class S3ImportSourceDict(TypedDict):
    s3_location_uri: str
    s3_bucket_region: str
    s3_bucket_access_role_arn: str
