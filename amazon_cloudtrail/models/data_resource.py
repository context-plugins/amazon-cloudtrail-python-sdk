from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataResource(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The resource type in which you want to log data events. You can specify the following basic event selector
    resource types: AWS::DynamoDB::Table AWS::Lambda::Function AWS::S3::Object Additional resource types are available
    through advanced event selectors. For more information, see AdvancedEventSelector."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """An array of Amazon Resource Name (ARN) strings or partial ARN strings for the specified resource type. To log
    data events for all objects in all S3 buckets in your Amazon Web Services account, specify the prefix as arn:aws:s3.
    This also enables logging of data event activity performed by any user or role in your Amazon Web Services account,
    even if that activity is performed on a bucket that belongs to another Amazon Web Services account. To log data
    events for all objects in an S3 bucket, specify the bucket and an empty object prefix such as
    arn:aws:s3:::amzn-s3-demo-bucket1/. The trail logs"""


class DataResourceDict(TypedDict):
    type_: NotRequired[str]
    values: NotRequired[list[str]]
