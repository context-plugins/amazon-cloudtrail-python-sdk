from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_trail_error import CreateTrailErrorBody, create_trail_error_mapper
from ..errors.delete_trail_error import DeleteTrailErrorBody, delete_trail_error_mapper
from ..errors.describe_trails_error import DescribeTrailsErrorBody, describe_trails_error_mapper
from ..errors.get_trail_error import GetTrailErrorBody, get_trail_error_mapper
from ..errors.list_trails_error import ListTrailsErrorBody, list_trails_error_mapper
from ..errors.update_trail_error import UpdateTrailErrorBody, update_trail_error_mapper
from ..models.enums.x_amz_target_aws_cloud_trail_trails_api import XAmzTargetAwsCloudTrailTrailsApiOrStr
from ..models.enums.x_amz_target_delete_trail import XAmzTargetDeleteTrailOrStr
from ..models.enums.x_amz_target_describe_trails import XAmzTargetDescribeTrailsOrStr
from ..models.enums.x_amz_target_get_trail import XAmzTargetGetTrailOrStr
from ..models.enums.x_amz_target_list_trails import XAmzTargetListTrailsOrStr
from ..models.enums.x_amz_target_update_trail import XAmzTargetUpdateTrailOrStr
from ..server.server import Server


class Trails:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrailsWithRawResponse(client, server, auth)

    def create_trail(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailTrailsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a trail that specifies the settings for delivery of log data to an Amazon S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; CloudTrailInvalidClientTokenIdException;
                CloudWatchLogsDeliveryUnavailableException; InsufficientDependencyServiceAccessPermissionException;
                InsufficientEncryptionPolicyException; InvalidCloudWatchLogsLogGroupArnException;
                InvalidCloudWatchLogsRoleArnException; InvalidKmsKeyIdException; InvalidParameterCombinationException;
                InvalidParameterException; InvalidS3BucketNameException; InvalidS3PrefixException;
                InvalidSnsTopicNameException; InvalidTagParameterException; InvalidTrailNameException; KmsException;
                KmsKeyDisabledException; KmsKeyNotFoundException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; OrganizationNotInAllFeaturesModeException; TagsLimitExceededException;
                TrailAlreadyExistsException; UnsupportedOperationException ConflictException
                InsufficientS3BucketPolicyException; InsufficientSnsTopicPolicyException;
                MaximumNumberOfTrailsExceededException; NoManagementAccountSLRExistsException
                OrganizationsNotInUseException; S3BucketDoesNotExistException; TrailNotProvidedException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_trail(x_amz_target, request_options=request_options))

    def delete_trail(
        self, x_amz_target: XAmzTargetDeleteTrailOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a trail. This operation must be called from the Region in which the trail was created. DeleteTrail
        cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled in all
        Regions. While deleting a CloudTrail trail is an irreversible action, CloudTrail does not delete log files in
        the Amazon S3 bucket for that trail, the Amazon S3 bucket itself, or the CloudWatchlog group to which the trail
        delivers events. Deleting a multi-Region trail will stop logging of events in all Amazon Web Services Regions
        enabled in your Amazon Web Services account. Deleting a single-Region trail will stop logging of events in that
        Region only. It will not stop logging of events in other Regions even if the trails in those other Regions have
        identical names to the deleted trail. For information about account closure and deletion of CloudTrail trails,
        see https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-account-closure.html.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InsufficientDependencyServiceAccessPermissionException;
                InvalidHomeRegionException; InvalidTrailNameException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; UnsupportedOperationException ConflictException
                NoManagementAccountSLRExistsException ThrottlingException TrailNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_trail(x_amz_target, request_options=request_options))

    def describe_trails(
        self, x_amz_target: XAmzTargetDescribeTrailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves settings for one or more trails associated with the current Region for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_trails(x_amz_target, request_options=request_options))

    def get_trail(
        self, x_amz_target: XAmzTargetGetTrailOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns settings information for a specified trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException TrailNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_trail(x_amz_target, request_options=request_options))

    def list_trails(
        self, x_amz_target: XAmzTargetListTrailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists trails that are in the current account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotPermittedException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_trails(x_amz_target, request_options=request_options))

    def update_trail(
        self, x_amz_target: XAmzTargetUpdateTrailOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates trail settings that control what events you are logging, and how to handle log files. Changes to a
        trail do not require stopping the CloudTrail service. Use this action to designate an existing bucket for log
        delivery. If the existing bucket has previously been a target for CloudTrail log files, an IAM policy exists for
        the bucket. UpdateTrail must be called from the Region in which the trail was created; otherwise, an
        InvalidHomeRegionException is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; CloudTrailARNInvalidException;
                CloudTrailInvalidClientTokenIdException; CloudWatchLogsDeliveryUnavailableException;
                InsufficientDependencyServiceAccessPermissionException; InsufficientEncryptionPolicyException;
                InvalidCloudWatchLogsLogGroupArnException; InvalidCloudWatchLogsRoleArnException;
                InvalidEventSelectorsException; InvalidHomeRegionException; InvalidKmsKeyIdException;
                InvalidParameterCombinationException; InvalidParameterException; InvalidS3BucketNameException;
                InvalidS3PrefixException; InvalidSnsTopicNameException; InvalidTrailNameException; KmsException;
                KmsKeyDisabledException; KmsKeyNotFoundException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; OrganizationNotInAllFeaturesModeException; UnsupportedOperationException
                ConflictException InsufficientS3BucketPolicyException; InsufficientSnsTopicPolicyException;
                NoManagementAccountSLRExistsException OrganizationsNotInUseException; S3BucketDoesNotExistException;
                TrailNotFoundException; TrailNotProvidedException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_trail(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TrailsWithRawResponse:
        return self._with_raw_response


class AsyncTrails:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrailsWithRawResponse(client, server, auth)

    async def create_trail(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailTrailsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a trail that specifies the settings for delivery of log data to an Amazon S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; CloudTrailInvalidClientTokenIdException;
                CloudWatchLogsDeliveryUnavailableException; InsufficientDependencyServiceAccessPermissionException;
                InsufficientEncryptionPolicyException; InvalidCloudWatchLogsLogGroupArnException;
                InvalidCloudWatchLogsRoleArnException; InvalidKmsKeyIdException; InvalidParameterCombinationException;
                InvalidParameterException; InvalidS3BucketNameException; InvalidS3PrefixException;
                InvalidSnsTopicNameException; InvalidTagParameterException; InvalidTrailNameException; KmsException;
                KmsKeyDisabledException; KmsKeyNotFoundException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; OrganizationNotInAllFeaturesModeException; TagsLimitExceededException;
                TrailAlreadyExistsException; UnsupportedOperationException ConflictException
                InsufficientS3BucketPolicyException; InsufficientSnsTopicPolicyException;
                MaximumNumberOfTrailsExceededException; NoManagementAccountSLRExistsException
                OrganizationsNotInUseException; S3BucketDoesNotExistException; TrailNotProvidedException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_trail(x_amz_target, request_options=request_options))

    async def delete_trail(
        self, x_amz_target: XAmzTargetDeleteTrailOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a trail. This operation must be called from the Region in which the trail was created. DeleteTrail
        cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled in all
        Regions. While deleting a CloudTrail trail is an irreversible action, CloudTrail does not delete log files in
        the Amazon S3 bucket for that trail, the Amazon S3 bucket itself, or the CloudWatchlog group to which the trail
        delivers events. Deleting a multi-Region trail will stop logging of events in all Amazon Web Services Regions
        enabled in your Amazon Web Services account. Deleting a single-Region trail will stop logging of events in that
        Region only. It will not stop logging of events in other Regions even if the trails in those other Regions have
        identical names to the deleted trail. For information about account closure and deletion of CloudTrail trails,
        see https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-account-closure.html.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InsufficientDependencyServiceAccessPermissionException;
                InvalidHomeRegionException; InvalidTrailNameException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; UnsupportedOperationException ConflictException
                NoManagementAccountSLRExistsException ThrottlingException TrailNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_trail(x_amz_target, request_options=request_options))

    async def describe_trails(
        self, x_amz_target: XAmzTargetDescribeTrailsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves settings for one or more trails associated with the current Region for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_trails(x_amz_target, request_options=request_options))

    async def get_trail(
        self, x_amz_target: XAmzTargetGetTrailOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns settings information for a specified trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException TrailNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_trail(x_amz_target, request_options=request_options))

    async def list_trails(
        self, x_amz_target: XAmzTargetListTrailsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists trails that are in the current account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotPermittedException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_trails(x_amz_target, request_options=request_options))

    async def update_trail(
        self, x_amz_target: XAmzTargetUpdateTrailOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates trail settings that control what events you are logging, and how to handle log files. Changes to a
        trail do not require stopping the CloudTrail service. Use this action to designate an existing bucket for log
        delivery. If the existing bucket has previously been a target for CloudTrail log files, an IAM policy exists for
        the bucket. UpdateTrail must be called from the Region in which the trail was created; otherwise, an
        InvalidHomeRegionException is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; CloudTrailARNInvalidException;
                CloudTrailInvalidClientTokenIdException; CloudWatchLogsDeliveryUnavailableException;
                InsufficientDependencyServiceAccessPermissionException; InsufficientEncryptionPolicyException;
                InvalidCloudWatchLogsLogGroupArnException; InvalidCloudWatchLogsRoleArnException;
                InvalidEventSelectorsException; InvalidHomeRegionException; InvalidKmsKeyIdException;
                InvalidParameterCombinationException; InvalidParameterException; InvalidS3BucketNameException;
                InvalidS3PrefixException; InvalidSnsTopicNameException; InvalidTrailNameException; KmsException;
                KmsKeyDisabledException; KmsKeyNotFoundException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; OrganizationNotInAllFeaturesModeException; UnsupportedOperationException
                ConflictException InsufficientS3BucketPolicyException; InsufficientSnsTopicPolicyException;
                NoManagementAccountSLRExistsException OrganizationsNotInUseException; S3BucketDoesNotExistException;
                TrailNotFoundException; TrailNotProvidedException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_trail(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTrailsWithRawResponse:
        return self._with_raw_response


class TrailsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_trail(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailTrailsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTrailErrorBody]:
        """Creates a trail that specifies the settings for delivery of log data to an Amazon S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTrail"),
            headers=[
                param[XAmzTargetAwsCloudTrailTrailsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_trail_error_mapper,
            request_options=request_options,
        )

    def delete_trail(
        self, x_amz_target: XAmzTargetDeleteTrailOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTrailErrorBody]:
        """Deletes a trail. This operation must be called from the Region in which the trail was created. DeleteTrail
        cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled in all
        Regions. While deleting a CloudTrail trail is an irreversible action, CloudTrail does not delete log files in
        the Amazon S3 bucket for that trail, the Amazon S3 bucket itself, or the CloudWatchlog group to which the trail
        delivers events. Deleting a multi-Region trail will stop logging of events in all Amazon Web Services Regions
        enabled in your Amazon Web Services account. Deleting a single-Region trail will stop logging of events in that
        Region only. It will not stop logging of events in other Regions even if the trails in those other Regions have
        identical names to the deleted trail. For information about account closure and deletion of CloudTrail trails,
        see https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-account-closure.html.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTrail"),
            headers=[
                param[XAmzTargetDeleteTrailOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_trail_error_mapper,
            request_options=request_options,
        )

    def describe_trails(
        self, x_amz_target: XAmzTargetDescribeTrailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTrailsErrorBody]:
        """Retrieves settings for one or more trails associated with the current Region for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTrails"),
            headers=[
                param[XAmzTargetDescribeTrailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_trails_error_mapper,
            request_options=request_options,
        )

    def get_trail(
        self, x_amz_target: XAmzTargetGetTrailOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTrailErrorBody]:
        """Returns settings information for a specified trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTrail"),
            headers=[
                param[XAmzTargetGetTrailOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_trail_error_mapper,
            request_options=request_options,
        )

    def list_trails(
        self, x_amz_target: XAmzTargetListTrailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTrailsErrorBody]:
        """Lists trails that are in the current account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTrails"),
            headers=[
                param[XAmzTargetListTrailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_trails_error_mapper,
            request_options=request_options,
        )

    def update_trail(
        self, x_amz_target: XAmzTargetUpdateTrailOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTrailErrorBody]:
        """Updates trail settings that control what events you are logging, and how to handle log files. Changes to a
        trail do not require stopping the CloudTrail service. Use this action to designate an existing bucket for log
        delivery. If the existing bucket has previously been a target for CloudTrail log files, an IAM policy exists for
        the bucket. UpdateTrail must be called from the Region in which the trail was created; otherwise, an
        InvalidHomeRegionException is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTrail"),
            headers=[
                param[XAmzTargetUpdateTrailOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_trail_error_mapper,
            request_options=request_options,
        )


class AsyncTrailsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_trail(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailTrailsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTrailErrorBody]:
        """Creates a trail that specifies the settings for delivery of log data to an Amazon S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTrail"),
            headers=[
                param[XAmzTargetAwsCloudTrailTrailsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_trail_error_mapper,
            request_options=request_options,
        )

    async def delete_trail(
        self, x_amz_target: XAmzTargetDeleteTrailOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTrailErrorBody]:
        """Deletes a trail. This operation must be called from the Region in which the trail was created. DeleteTrail
        cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled in all
        Regions. While deleting a CloudTrail trail is an irreversible action, CloudTrail does not delete log files in
        the Amazon S3 bucket for that trail, the Amazon S3 bucket itself, or the CloudWatchlog group to which the trail
        delivers events. Deleting a multi-Region trail will stop logging of events in all Amazon Web Services Regions
        enabled in your Amazon Web Services account. Deleting a single-Region trail will stop logging of events in that
        Region only. It will not stop logging of events in other Regions even if the trails in those other Regions have
        identical names to the deleted trail. For information about account closure and deletion of CloudTrail trails,
        see https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-account-closure.html.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTrail"),
            headers=[
                param[XAmzTargetDeleteTrailOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_trail_error_mapper,
            request_options=request_options,
        )

    async def describe_trails(
        self, x_amz_target: XAmzTargetDescribeTrailsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTrailsErrorBody]:
        """Retrieves settings for one or more trails associated with the current Region for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTrails"),
            headers=[
                param[XAmzTargetDescribeTrailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_trails_error_mapper,
            request_options=request_options,
        )

    async def get_trail(
        self, x_amz_target: XAmzTargetGetTrailOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTrailErrorBody]:
        """Returns settings information for a specified trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTrail"),
            headers=[
                param[XAmzTargetGetTrailOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_trail_error_mapper,
            request_options=request_options,
        )

    async def list_trails(
        self, x_amz_target: XAmzTargetListTrailsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTrailsErrorBody]:
        """Lists trails that are in the current account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTrails"),
            headers=[
                param[XAmzTargetListTrailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_trails_error_mapper,
            request_options=request_options,
        )

    async def update_trail(
        self, x_amz_target: XAmzTargetUpdateTrailOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTrailErrorBody]:
        """Updates trail settings that control what events you are logging, and how to handle log files. Changes to a
        trail do not require stopping the CloudTrail service. Use this action to designate an existing bucket for log
        delivery. If the existing bucket has previously been a target for CloudTrail log files, an IAM policy exists for
        the bucket. UpdateTrail must be called from the Region in which the trail was created; otherwise, an
        InvalidHomeRegionException is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTrail"),
            headers=[
                param[XAmzTargetUpdateTrailOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_trail_error_mapper,
            request_options=request_options,
        )
