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
from ..errors.add_tags_error import AddTagsErrorBody, add_tags_error_mapper
from ..errors.list_tags_error import ListTagsErrorBody, list_tags_error_mapper
from ..errors.remove_tags_error import RemoveTagsErrorBody, remove_tags_error_mapper
from ..models.enums.x_amz_target_aws_cloud_trail_tag_api import XAmzTargetAwsCloudTrailTagApiOrStr
from ..models.enums.x_amz_target_list_tags import XAmzTargetListTagsOrStr
from ..models.enums.x_amz_target_remove_tags import XAmzTargetRemoveTagsOrStr
from ..server.server import Server


class TagApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagApiWithRawResponse(client, server, auth)

    def add_tags(
        self, x_amz_target: XAmzTargetAwsCloudTrailTagApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds one or more tags to a trail, event data store, dashboard, or channel, up to a limit of 50. Overwrites an
        existing tag's value when a new value is specified for an existing tag key. Tag key names must be unique; you
        cannot have two keys with the same name but different values. If you specify a key without a value, the tag will
        be created with the specified key and a value of null. You can tag a trail or event data store that applies to
        all Amazon Web Services Regions only from the Region in which the trail or event data store was created (also
        known as its home Region).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; CloudTrailARNInvalidException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InvalidTagParameterException; InvalidTrailNameException;
                NotOrganizationMasterAccountException; OperationNotPermittedException; ResourceNotFoundException;
                ResourceTypeNotSupportedException; TagsLimitExceededException; UnsupportedOperationException
                ChannelNotFoundException; EventDataStoreNotFoundException ConflictException
                NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_tags(x_amz_target, request_options=request_options))

    def list_tags(
        self, x_amz_target: XAmzTargetListTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the tags for the specified trails, event data stores, dashboards, or channels in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; CloudTrailARNInvalidException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InvalidTokenException; InvalidTrailNameException;
                OperationNotPermittedException; ResourceNotFoundException; ResourceTypeNotSupportedException;
                UnsupportedOperationException EventDataStoreNotFoundException NoManagementAccountSLRExistsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags(x_amz_target, request_options=request_options))

    def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified tags from a trail, event data store, dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; CloudTrailARNInvalidException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InvalidTagParameterException; InvalidTrailNameException;
                NotOrganizationMasterAccountException; OperationNotPermittedException; ResourceNotFoundException;
                ResourceTypeNotSupportedException; UnsupportedOperationException ChannelNotFoundException;
                EventDataStoreNotFoundException ConflictException NoManagementAccountSLRExistsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TagApiWithRawResponse:
        return self._with_raw_response


class AsyncTagApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagApiWithRawResponse(client, server, auth)

    async def add_tags(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailTagApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to a trail, event data store, dashboard, or channel, up to a limit of 50. Overwrites an
        existing tag's value when a new value is specified for an existing tag key. Tag key names must be unique; you
        cannot have two keys with the same name but different values. If you specify a key without a value, the tag will
        be created with the specified key and a value of null. You can tag a trail or event data store that applies to
        all Amazon Web Services Regions only from the Region in which the trail or event data store was created (also
        known as its home Region).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; CloudTrailARNInvalidException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InvalidTagParameterException; InvalidTrailNameException;
                NotOrganizationMasterAccountException; OperationNotPermittedException; ResourceNotFoundException;
                ResourceTypeNotSupportedException; TagsLimitExceededException; UnsupportedOperationException
                ChannelNotFoundException; EventDataStoreNotFoundException ConflictException
                NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags(x_amz_target, request_options=request_options))

    async def list_tags(
        self, x_amz_target: XAmzTargetListTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the tags for the specified trails, event data stores, dashboards, or channels in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; CloudTrailARNInvalidException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InvalidTokenException; InvalidTrailNameException;
                OperationNotPermittedException; ResourceNotFoundException; ResourceTypeNotSupportedException;
                UnsupportedOperationException EventDataStoreNotFoundException NoManagementAccountSLRExistsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tags(x_amz_target, request_options=request_options))

    async def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified tags from a trail, event data store, dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelARNInvalidException; CloudTrailARNInvalidException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InvalidTagParameterException; InvalidTrailNameException;
                NotOrganizationMasterAccountException; OperationNotPermittedException; ResourceNotFoundException;
                ResourceTypeNotSupportedException; UnsupportedOperationException ChannelNotFoundException;
                EventDataStoreNotFoundException ConflictException NoManagementAccountSLRExistsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.remove_tags(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagApiWithRawResponse:
        return self._with_raw_response


class TagApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags(
        self, x_amz_target: XAmzTargetAwsCloudTrailTagApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddTagsErrorBody]:
        """Adds one or more tags to a trail, event data store, dashboard, or channel, up to a limit of 50. Overwrites an
        existing tag's value when a new value is specified for an existing tag key. Tag key names must be unique; you
        cannot have two keys with the same name but different values. If you specify a key without a value, the tag will
        be created with the specified key and a value of null. You can tag a trail or event data store that applies to
        all Amazon Web Services Regions only from the Region in which the trail or event data store was created (also
        known as its home Region).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTags"),
            headers=[
                param[XAmzTargetAwsCloudTrailTagApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    def list_tags(
        self, x_amz_target: XAmzTargetListTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsErrorBody]:
        """Lists the tags for the specified trails, event data stores, dashboards, or channels in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTags"),
            headers=[
                param[XAmzTargetListTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_error_mapper,
            request_options=request_options,
        )

    def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTagsErrorBody]:
        """Removes the specified tags from a trail, event data store, dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTags"),
            headers=[
                param[XAmzTargetRemoveTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )


class AsyncTagApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailTagApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsErrorBody]:
        """Adds one or more tags to a trail, event data store, dashboard, or channel, up to a limit of 50. Overwrites an
        existing tag's value when a new value is specified for an existing tag key. Tag key names must be unique; you
        cannot have two keys with the same name but different values. If you specify a key without a value, the tag will
        be created with the specified key and a value of null. You can tag a trail or event data store that applies to
        all Amazon Web Services Regions only from the Region in which the trail or event data store was created (also
        known as its home Region).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTags"),
            headers=[
                param[XAmzTargetAwsCloudTrailTagApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    async def list_tags(
        self, x_amz_target: XAmzTargetListTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsErrorBody]:
        """Lists the tags for the specified trails, event data stores, dashboards, or channels in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTags"),
            headers=[
                param[XAmzTargetListTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_error_mapper,
            request_options=request_options,
        )

    async def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTagsErrorBody]:
        """Removes the specified tags from a trail, event data store, dashboard, or channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTags"),
            headers=[
                param[XAmzTargetRemoveTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )
