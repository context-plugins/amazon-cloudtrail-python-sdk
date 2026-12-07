from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateTrailResponse(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Specifies the name of the trail."""

    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="S3BucketName")
    """Specifies the name of the Amazon S3 bucket designated for publishing log files."""

    s3_key_prefix: Optional[str] = Field(default=UNSET, alias="S3KeyPrefix")
    """Specifies the Amazon S3 key prefix that comes after the name of the bucket you have designated for log file
    delivery. For more information, see Finding Your IAM Log Files."""

    sns_topic_name: Optional[str] = Field(default=UNSET, alias="SnsTopicName")
    """This field is no longer in use. Use SnsTopicARN."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="SnsTopicARN")
    """Specifies the ARN of the Amazon SNS topic that CloudTrail uses to send notifications when log files are
    delivered. The following is the format of a topic ARN. arn:aws:sns:us-east-2:123456789012:MyTopic"""

    include_global_service_events: Optional[bool] = Field(default=UNSET, alias="IncludeGlobalServiceEvents")
    """Specifies whether the trail is publishing events from global services such as IAM to the log files. Setting this
    value to true only delivers global service events to the trail if the trail is multi-Region or if the trail's home
    Region is the partition leader Region (for example, us-east-1)."""

    is_multi_region_trail: Optional[bool] = Field(default=UNSET, alias="IsMultiRegionTrail")
    """Specifies whether the trail exists in one Region or in all Regions."""

    trail_arn: Optional[str] = Field(default=UNSET, alias="TrailARN")
    """Specifies the ARN of the trail that was updated. The following is the format of a trail ARN.
    arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail"""

    log_file_validation_enabled: Optional[bool] = Field(default=UNSET, alias="LogFileValidationEnabled")
    """Specifies whether log file integrity validation is enabled."""

    cloud_watch_logs_log_group_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogsLogGroupArn")
    """Specifies the Amazon Resource Name (ARN) of the log group to which CloudTrail logs are delivered."""

    cloud_watch_logs_role_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogsRoleArn")
    """Specifies the role for the CloudWatch Logs endpoint to assume to write to a user's log group."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Specifies the KMS key ID that encrypts the logs and digest files delivered by CloudTrail. The value is a fully
    specified ARN to a KMS key in the following format.
    arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012"""

    is_organization_trail: Optional[bool] = Field(default=UNSET, alias="IsOrganizationTrail")
    """Specifies whether the trail is an organization trail."""

    recursive_logging: Optional[bool] = Field(default=UNSET, alias="RecursiveLogging")
    """Specifies whether recursive logging is enabled for the trail."""


class UpdateTrailResponseDict(TypedDict):
    name: NotRequired[str]
    s3_bucket_name: NotRequired[str]
    s3_key_prefix: NotRequired[str]
    sns_topic_name: NotRequired[str]
    sns_topic_arn: NotRequired[str]
    include_global_service_events: NotRequired[bool]
    is_multi_region_trail: NotRequired[bool]
    trail_arn: NotRequired[str]
    log_file_validation_enabled: NotRequired[bool]
    cloud_watch_logs_log_group_arn: NotRequired[str]
    cloud_watch_logs_role_arn: NotRequired[str]
    kms_key_id: NotRequired[str]
    is_organization_trail: NotRequired[bool]
    recursive_logging: NotRequired[bool]
