from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetTrailStatusResponse(SdkBaseModel):
    is_logging: Optional[bool] = Field(default=UNSET, alias="IsLogging")
    """Whether the CloudTrail trail is currently logging Amazon Web Services API calls."""

    latest_delivery_error: Optional[str] = Field(default=UNSET, alias="LatestDeliveryError")
    """Displays any Amazon S3 error that CloudTrail encountered when attempting to deliver log files to the designated
    bucket. For more information, see Error Responses in the Amazon S3 API Reference. This error occurs only when there
    is a problem with the destination S3 bucket, and does not occur for requests that time out. To resolve the issue,
    fix the bucket policy so that CloudTrail can write to the bucket; or create a new bucket and call UpdateTrail to
    specify the new bucket."""

    latest_notification_error: Optional[str] = Field(default=UNSET, alias="LatestNotificationError")
    """Displays any Amazon SNS error that CloudTrail encountered when attempting to send a notification. For more
    information about Amazon SNS errors, see the Amazon SNS Developer Guide."""

    latest_delivery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestDeliveryTime")
    """Specifies the date and time that CloudTrail last delivered log files to an account's Amazon S3 bucket."""

    latest_notification_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestNotificationTime")
    """Specifies the date and time of the most recent Amazon SNS notification that CloudTrail has written a new log file
    to an account's Amazon S3 bucket."""

    start_logging_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartLoggingTime")
    """Specifies the most recent date and time when CloudTrail started recording API calls for an Amazon Web Services
    account."""

    stop_logging_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StopLoggingTime")
    """Specifies the most recent date and time when CloudTrail stopped recording API calls for an Amazon Web Services
    account."""

    latest_cloud_watch_logs_delivery_error: Optional[str] = Field(
        default=UNSET, alias="LatestCloudWatchLogsDeliveryError"
    )
    """Displays any CloudWatch Logs error that CloudTrail encountered when attempting to deliver logs to CloudWatch
    Logs."""

    latest_cloud_watch_logs_delivery_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="LatestCloudWatchLogsDeliveryTime"
    )
    """Displays the most recent date and time when CloudTrail delivered logs to CloudWatch Logs."""

    latest_digest_delivery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestDigestDeliveryTime")
    """Specifies the date and time that CloudTrail last delivered a digest file to an account's Amazon S3 bucket."""

    latest_digest_delivery_error: Optional[str] = Field(default=UNSET, alias="LatestDigestDeliveryError")
    """Displays any Amazon S3 error that CloudTrail encountered when attempting to deliver a digest file to the
    designated bucket. For more information, see Error Responses in the Amazon S3 API Reference. This error occurs only
    when there is a problem with the destination S3 bucket, and does not occur for requests that time out. To resolve
    the issue, fix the bucket policy so that CloudTrail can write to the bucket; or create a new bucket and call
    UpdateTrail to specify the new bucket."""

    latest_delivery_attempt_time: Optional[str] = Field(default=UNSET, alias="LatestDeliveryAttemptTime")
    """This field is no longer in use."""

    latest_notification_attempt_time: Optional[str] = Field(default=UNSET, alias="LatestNotificationAttemptTime")
    """This field is no longer in use."""

    latest_notification_attempt_succeeded: Optional[str] = Field(
        default=UNSET, alias="LatestNotificationAttemptSucceeded"
    )
    """This field is no longer in use."""

    latest_delivery_attempt_succeeded: Optional[str] = Field(default=UNSET, alias="LatestDeliveryAttemptSucceeded")
    """This field is no longer in use."""

    time_logging_started: Optional[str] = Field(default=UNSET, alias="TimeLoggingStarted")
    """This field is no longer in use."""

    time_logging_stopped: Optional[str] = Field(default=UNSET, alias="TimeLoggingStopped")
    """This field is no longer in use."""


class GetTrailStatusResponseDict(TypedDict):
    is_logging: NotRequired[bool]
    latest_delivery_error: NotRequired[str]
    latest_notification_error: NotRequired[str]
    latest_delivery_time: NotRequired[RFC3339DateTime]
    latest_notification_time: NotRequired[RFC3339DateTime]
    start_logging_time: NotRequired[RFC3339DateTime]
    stop_logging_time: NotRequired[RFC3339DateTime]
    latest_cloud_watch_logs_delivery_error: NotRequired[str]
    latest_cloud_watch_logs_delivery_time: NotRequired[RFC3339DateTime]
    latest_digest_delivery_time: NotRequired[RFC3339DateTime]
    latest_digest_delivery_error: NotRequired[str]
    latest_delivery_attempt_time: NotRequired[str]
    latest_notification_attempt_time: NotRequired[str]
    latest_notification_attempt_succeeded: NotRequired[str]
    latest_delivery_attempt_succeeded: NotRequired[str]
    time_logging_started: NotRequired[str]
    time_logging_stopped: NotRequired[str]
