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
from ..errors.delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from ..errors.get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from ..errors.put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from ..models.enums.x_amz_target_aws_cloud_trail_resource_policy_api import (
    XAmzTargetAwsCloudTrailResourcePolicyApiOrStr,
)
from ..models.enums.x_amz_target_get_resource_policy import XAmzTargetGetResourcePolicyOrStr
from ..models.enums.x_amz_target_put_resource_policy import XAmzTargetPutResourcePolicyOrStr
from ..server.server import Server


class ResourcePolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourcePolicyWithRawResponse(client, server, auth)

    def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailResourcePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the resource-based policy attached to the CloudTrail event data store, dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException OperationNotPermittedException; ResourceARNNotValidException;
                ResourceNotFoundException; ResourceTypeNotSupportedException; UnsupportedOperationException
                ResourcePolicyNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_resource_policy(x_amz_target, request_options=request_options))

    def get_resource_policy(
        self, x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the JSON text of the resource-based policy document attached to the CloudTrail event data store,
        dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotPermittedException; ResourceARNNotValidException; ResourceNotFoundException;
                ResourceTypeNotSupportedException; UnsupportedOperationException ResourcePolicyNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy(x_amz_target, request_options=request_options))

    def put_resource_policy(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Attaches a resource-based permission policy to a CloudTrail event data store, dashboard, or channel. For more
        information about resource-based policies, see CloudTrail resource-based policy examples in the CloudTrail User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException OperationNotPermittedException; ResourceARNNotValidException;
                ResourceNotFoundException; ResourcePolicyNotValidException; ResourceTypeNotSupportedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_resource_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ResourcePolicyWithRawResponse:
        return self._with_raw_response


class AsyncResourcePolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourcePolicyWithRawResponse(client, server, auth)

    async def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailResourcePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the resource-based policy attached to the CloudTrail event data store, dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException OperationNotPermittedException; ResourceARNNotValidException;
                ResourceNotFoundException; ResourceTypeNotSupportedException; UnsupportedOperationException
                ResourcePolicyNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_policy(x_amz_target, request_options=request_options)
        )

    async def get_resource_policy(
        self,
        x_amz_target: XAmzTargetGetResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the JSON text of the resource-based policy document attached to the CloudTrail event data store,
        dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotPermittedException; ResourceARNNotValidException; ResourceNotFoundException;
                ResourceTypeNotSupportedException; UnsupportedOperationException ResourcePolicyNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy(x_amz_target, request_options=request_options))

    async def put_resource_policy(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a resource-based permission policy to a CloudTrail event data store, dashboard, or channel. For more
        information about resource-based policies, see CloudTrail resource-based policy examples in the CloudTrail User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException OperationNotPermittedException; ResourceARNNotValidException;
                ResourceNotFoundException; ResourcePolicyNotValidException; ResourceTypeNotSupportedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_resource_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncResourcePolicyWithRawResponse:
        return self._with_raw_response


class ResourcePolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailResourcePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourcePolicyErrorBody]:
        """Deletes the resource-based policy attached to the CloudTrail event data store, dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetAwsCloudTrailResourcePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy(
        self, x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Retrieves the JSON text of the resource-based policy document attached to the CloudTrail event data store,
        dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourcePolicy"),
            headers=[
                param[XAmzTargetGetResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutResourcePolicyErrorBody]:
        """Attaches a resource-based permission policy to a CloudTrail event data store, dashboard, or channel. For more
        information about resource-based policies, see CloudTrail resource-based policy examples in the CloudTrail User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )


class AsyncResourcePolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailResourcePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourcePolicyErrorBody]:
        """Deletes the resource-based policy attached to the CloudTrail event data store, dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetAwsCloudTrailResourcePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy(
        self,
        x_amz_target: XAmzTargetGetResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Retrieves the JSON text of the resource-based policy document attached to the CloudTrail event data store,
        dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourcePolicy"),
            headers=[
                param[XAmzTargetGetResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutResourcePolicyErrorBody]:
        """Attaches a resource-based permission policy to a CloudTrail event data store, dashboard, or channel. For more
        information about resource-based policies, see CloudTrail resource-based policy examples in the CloudTrail User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )
