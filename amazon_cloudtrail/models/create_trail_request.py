from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateTrailRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """Specifies the name of the trail. The name must meet the following requirements: Contain only ASCII letters (a-z,
    A-Z), numbers (0-9), periods (.), underscores (_), or dashes (-) Start with a letter or number, and end with a
    letter or number Be between 3 and 128 characters Have no adjacent periods, underscores or dashes. Names like
    my-_namespace and my--namespace are not valid. Not be in IP address format (for example, 192.168.5.4)"""

    s3_bucket_name: str = Field(alias="S3BucketName")
    """Specifies the name of the Amazon S3 bucket designated for publishing log files. For information about bucket
    naming rules, see Bucket naming rules in the Amazon Simple Storage Service User Guide."""

    s3_key_prefix: Optional[str] = Field(default=UNSET, alias="S3KeyPrefix")
    """Specifies the Amazon S3 key prefix that comes after the name of the bucket you have designated for log file
    delivery. For more information, see Finding Your CloudTrail Log Files. The maximum length is 200 characters."""

    sns_topic_name: Optional[str] = Field(default=UNSET, alias="SnsTopicName")
    """Specifies the name or ARN of the Amazon SNS topic defined for notification of log file delivery. The maximum
    length is 256 characters."""

    include_global_service_events: Optional[bool] = Field(default=UNSET, alias="IncludeGlobalServiceEvents")
    """Specifies whether the trail is publishing events from global services such as IAM to the log files. Setting this
    value to true only delivers global service events to the trail if the trail is multi-Region or if the trail's home
    Region is the partition leader Region (for example, us-east-1)."""

    is_multi_region_trail: Optional[bool] = Field(default=UNSET, alias="IsMultiRegionTrail")
    """Specifies whether the trail is created in the current Region or in all Regions. The default is false, which
    creates a trail only in the Region where you are signed in. As a best practice, consider creating trails that log
    events in all Regions."""

    enable_log_file_validation: Optional[bool] = Field(default=UNSET, alias="EnableLogFileValidation")
    """Specifies whether log file integrity validation is enabled. The default is false. When you disable log file
    integrity validation, the chain of digest files is broken after one hour. CloudTrail does not create digest files
    for log files that were delivered during a period in which log file integrity validation was disabled. For example,
    if you enable log file integrity validation at noon on January 1, disable it at noon on January 2, and re-enable it
    at noon on January 10, digest files will not be created for the log files delivered from noon on January 2 to noon
    on January 10. The same applies"""

    cloud_watch_logs_log_group_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogsLogGroupArn")
    """Specifies a log group name using an Amazon Resource Name (ARN), a unique identifier that represents the log group
    to which CloudTrail logs will be delivered. You must use a log group that exists in your account. Not required
    unless you specify CloudWatchLogsRoleArn."""

    cloud_watch_logs_role_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogsRoleArn")
    """Specifies the role for the CloudWatch Logs endpoint to assume to write to a user's log group. You must use a role
    that exists in your account."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Specifies the KMS key ID to use to encrypt the logs and digest files delivered by CloudTrail. The value can be an
    alias name prefixed by alias/, a fully specified ARN to an alias, a fully specified ARN to a key, or a globally
    unique identifier. CloudTrail also supports KMS multi-Region keys. For more information about multi-Region keys, see
    Using multi-Region keys in the Key Management Service Developer Guide. Examples: alias/MyAliasName
    arn:aws:kms:us-east-2:123456789012:alias/MyAliasName
    arn:aws:kms:us-east-2:123456789012:key/12345678-1234-1234-1234-123456789012 12345678-1234-1234-1234-12345"""

    is_organization_trail: Optional[bool] = Field(default=UNSET, alias="IsOrganizationTrail")
    """Specifies whether the trail is created for all accounts in an organization in Organizations, or only for the
    current Amazon Web Services account. The default is false, and cannot be true unless the call is made on behalf of
    an Amazon Web Services account that is the management account or delegated administrator account for an organization
    in Organizations."""

    tags_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagsList")
    recursive_logging: Optional[bool] = Field(default=UNSET, alias="RecursiveLogging")
    """Specifies whether recursive logging is enabled for the trail. If you set RecursiveLogging to false, CloudTrail
    suppresses events generated by CloudTrail when it delivers log files to your trail's destinations, including Amazon
    S3 and CloudWatch Logs. The default value is true."""


class CreateTrailRequestDict(TypedDict):
    name: str
    s3_bucket_name: str
    s3_key_prefix: NotRequired[str]
    sns_topic_name: NotRequired[str]
    include_global_service_events: NotRequired[bool]
    is_multi_region_trail: NotRequired[bool]
    enable_log_file_validation: NotRequired[bool]
    cloud_watch_logs_log_group_arn: NotRequired[str]
    cloud_watch_logs_role_arn: NotRequired[str]
    kms_key_id: NotRequired[str]
    is_organization_trail: NotRequired[bool]
    tags_list: NotRequired[list[TagModelDict]]
    recursive_logging: NotRequired[bool]
