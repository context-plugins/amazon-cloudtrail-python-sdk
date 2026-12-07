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
from ..errors.create_channel_error import CreateChannelErrorBody, create_channel_error_mapper
from ..errors.delete_channel_error import DeleteChannelErrorBody, delete_channel_error_mapper
from ..errors.get_channel_error import GetChannelErrorBody, get_channel_error_mapper
from ..errors.list_channels_error import ListChannelsErrorBody, list_channels_error_mapper
from ..errors.update_channel_error import UpdateChannelErrorBody, update_channel_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_channel import XAmzTargetDeleteChannelOrStr
from ..models.enums.x_amz_target_get_channel import XAmzTargetGetChannelOrStr
from ..models.enums.x_amz_target_list_channels import XAmzTargetListChannelsOrStr
from ..models.enums.x_amz_target_update_channel import XAmzTargetUpdateChannelOrStr
from ..server.server import Server


class ChannelApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ChannelApiWithRawResponse(client, server, auth)

    def create_channel(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a channel for CloudTrail to ingest events
        from a partner or external source. After you create a channel, a CloudTrail Lake event data store can log events
        from the partner or source that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelAlreadyExistsException; ChannelMaxLimitExceededException;
                EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InvalidEventDataStoreCategoryException; InvalidParameterException; InvalidSourceException;
                InvalidTagParameterException; OperationNotPermittedException; TagsLimitExceededException;
                UnsupportedOperationException EventDataStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_channel(x_amz_target, request_options=request_options))

    def delete_channel(
        self, x_amz_target: XAmzTargetDeleteChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Deletes a channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; OperationNotPermittedException; UnsupportedOperationException
                ChannelNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_channel(x_amz_target, request_options=request_options))

    def get_channel(
        self, x_amz_target: XAmzTargetGetChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about a specific channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; OperationNotPermittedException; UnsupportedOperationException
                ChannelNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_channel(x_amz_target, request_options=request_options))

    def list_channels(
        self, x_amz_target: XAmzTargetListChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Lists the channels in the current account, and their
        source names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; OperationNotPermittedException; UnsupportedOperationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.list_channels(x_amz_target, request_options=request_options))

    def update_channel(
        self, x_amz_target: XAmzTargetUpdateChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates a channel specified by a required channel ARN
        or UUID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelAlreadyExistsException; ChannelARNInvalidException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InvalidEventDataStoreCategoryException; InvalidParameterException;
                OperationNotPermittedException; UnsupportedOperationException ChannelNotFoundException;
                EventDataStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_channel(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ChannelApiWithRawResponse:
        return self._with_raw_response


class AsyncChannelApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncChannelApiWithRawResponse(client, server, auth)

    async def create_channel(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a channel for CloudTrail to ingest events
        from a partner or external source. After you create a channel, a CloudTrail Lake event data store can log events
        from the partner or source that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelAlreadyExistsException; ChannelMaxLimitExceededException;
                EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InvalidEventDataStoreCategoryException; InvalidParameterException; InvalidSourceException;
                InvalidTagParameterException; OperationNotPermittedException; TagsLimitExceededException;
                UnsupportedOperationException EventDataStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_channel(x_amz_target, request_options=request_options))

    async def delete_channel(
        self, x_amz_target: XAmzTargetDeleteChannelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Deletes a channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; OperationNotPermittedException; UnsupportedOperationException
                ChannelNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_channel(x_amz_target, request_options=request_options))

    async def get_channel(
        self, x_amz_target: XAmzTargetGetChannelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about a specific channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; OperationNotPermittedException; UnsupportedOperationException
                ChannelNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_channel(x_amz_target, request_options=request_options))

    async def list_channels(
        self, x_amz_target: XAmzTargetListChannelsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Lists the channels in the current account, and their
        source names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; OperationNotPermittedException; UnsupportedOperationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.list_channels(x_amz_target, request_options=request_options))

    async def update_channel(
        self, x_amz_target: XAmzTargetUpdateChannelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates a channel specified by a required channel ARN
        or UUID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelAlreadyExistsException; ChannelARNInvalidException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InvalidEventDataStoreCategoryException; InvalidParameterException;
                OperationNotPermittedException; UnsupportedOperationException ChannelNotFoundException;
                EventDataStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_channel(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncChannelApiWithRawResponse:
        return self._with_raw_response


class ChannelApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_channel(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateChannelErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a channel for CloudTrail to ingest events
        from a partner or external source. After you create a channel, a CloudTrail Lake event data store can log events
        from the partner or source that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateChannel"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_channel_error_mapper,
            request_options=request_options,
        )

    def delete_channel(
        self, x_amz_target: XAmzTargetDeleteChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteChannelErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Deletes a channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteChannel"),
            headers=[
                param[XAmzTargetDeleteChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_channel_error_mapper,
            request_options=request_options,
        )

    def get_channel(
        self, x_amz_target: XAmzTargetGetChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetChannelErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about a specific channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetChannel"),
            headers=[
                param[XAmzTargetGetChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_channel_error_mapper,
            request_options=request_options,
        )

    def list_channels(
        self, x_amz_target: XAmzTargetListChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListChannelsErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Lists the channels in the current account, and their
        source names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListChannels"),
            headers=[
                param[XAmzTargetListChannelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_channels_error_mapper,
            request_options=request_options,
        )

    def update_channel(
        self, x_amz_target: XAmzTargetUpdateChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateChannelErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates a channel specified by a required channel ARN
        or UUID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateChannel"),
            headers=[
                param[XAmzTargetUpdateChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_channel_error_mapper,
            request_options=request_options,
        )


class AsyncChannelApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_channel(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateChannelErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a channel for CloudTrail to ingest events
        from a partner or external source. After you create a channel, a CloudTrail Lake event data store can log events
        from the partner or source that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateChannel"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_channel_error_mapper,
            request_options=request_options,
        )

    async def delete_channel(
        self, x_amz_target: XAmzTargetDeleteChannelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteChannelErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Deletes a channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteChannel"),
            headers=[
                param[XAmzTargetDeleteChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_channel_error_mapper,
            request_options=request_options,
        )

    async def get_channel(
        self, x_amz_target: XAmzTargetGetChannelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetChannelErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about a specific channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetChannel"),
            headers=[
                param[XAmzTargetGetChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_channel_error_mapper,
            request_options=request_options,
        )

    async def list_channels(
        self, x_amz_target: XAmzTargetListChannelsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListChannelsErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Lists the channels in the current account, and their
        source names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListChannels"),
            headers=[
                param[XAmzTargetListChannelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_channels_error_mapper,
            request_options=request_options,
        )

    async def update_channel(
        self, x_amz_target: XAmzTargetUpdateChannelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateChannelErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates a channel specified by a required channel ARN
        or UUID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateChannel"),
            headers=[
                param[XAmzTargetUpdateChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_channel_error_mapper,
            request_options=request_options,
        )
