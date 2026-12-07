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
from ..errors.get_import_error import GetImportErrorBody, get_import_error_mapper
from ..errors.list_imports_error import ListImportsErrorBody, list_imports_error_mapper
from ..errors.start_import_error import StartImportErrorBody, start_import_error_mapper
from ..errors.stop_import_error import StopImportErrorBody, stop_import_error_mapper
from ..models.enums.x_amz_target_aws_cloud_trail_import_api import XAmzTargetAwsCloudTrailImportApiOrStr
from ..models.enums.x_amz_target_list_imports import XAmzTargetListImportsOrStr
from ..models.enums.x_amz_target_start_import import XAmzTargetStartImportOrStr
from ..models.enums.x_amz_target_stop_import import XAmzTargetStopImportOrStr
from ..server.server import Server


class ImportApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImportApiWithRawResponse(client, server, auth)

    def get_import(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailImportApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about a specific import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImportNotFoundException InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_import(x_amz_target, request_options=request_options))

    def list_imports(
        self, x_amz_target: XAmzTargetListImportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information on all imports, or a select set
        of imports by ImportStatus or Destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InvalidNextTokenException; InvalidParameterException;
                OperationNotPermittedException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_imports(x_amz_target, request_options=request_options))

    def start_import(
        self, x_amz_target: XAmzTargetStartImportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts an import of logged trail events from a source
        S3 bucket to a destination event data store. By default, CloudTrail only imports events contained in the S3
        bucket's CloudTrail prefix and the prefixes inside the CloudTrail prefix, and does not check prefixes for other
        Amazon Web Services services. If you want to import CloudTrail events contained in another prefix, you must
        include the prefix in the S3LocationUri. For more considerations about importing trail events, see
        Considerations for copying trail events in the CloudTrail User Guide. When you start a new import, the
        Destinations and ImportSource parameters are required. Before starting a new import, disable any access control
        lists (ACLs) attached to the source S3 bucket. For more information about disabling ACLs, see Controlling
        ownership of objects and disabling ACLs for your bucket. When you retry an import, the ImportID parameter is
        required. If th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountHasOngoingImportException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InsufficientEncryptionPolicyException;
                InvalidEventDataStoreCategoryException; InvalidEventDataStoreStatusException;
                InvalidImportSourceException; InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException EventDataStoreNotFoundException; ImportNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.start_import(x_amz_target, request_options=request_options))

    def stop_import(
        self, x_amz_target: XAmzTargetStopImportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Stops a specified import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImportNotFoundException InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_import(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ImportApiWithRawResponse:
        return self._with_raw_response


class AsyncImportApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImportApiWithRawResponse(client, server, auth)

    async def get_import(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailImportApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about a specific import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImportNotFoundException InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_import(x_amz_target, request_options=request_options))

    async def list_imports(
        self, x_amz_target: XAmzTargetListImportsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information on all imports, or a select set
        of imports by ImportStatus or Destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InvalidNextTokenException; InvalidParameterException;
                OperationNotPermittedException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_imports(x_amz_target, request_options=request_options))

    async def start_import(
        self, x_amz_target: XAmzTargetStartImportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts an import of logged trail events from a source
        S3 bucket to a destination event data store. By default, CloudTrail only imports events contained in the S3
        bucket's CloudTrail prefix and the prefixes inside the CloudTrail prefix, and does not check prefixes for other
        Amazon Web Services services. If you want to import CloudTrail events contained in another prefix, you must
        include the prefix in the S3LocationUri. For more considerations about importing trail events, see
        Considerations for copying trail events in the CloudTrail User Guide. When you start a new import, the
        Destinations and ImportSource parameters are required. Before starting a new import, disable any access control
        lists (ACLs) attached to the source S3 bucket. For more information about disabling ACLs, see Controlling
        ownership of objects and disabling ACLs for your bucket. When you retry an import, the ImportID parameter is
        required. If th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountHasOngoingImportException; EventDataStoreARNInvalidException;
                InactiveEventDataStoreException; InsufficientEncryptionPolicyException;
                InvalidEventDataStoreCategoryException; InvalidEventDataStoreStatusException;
                InvalidImportSourceException; InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException EventDataStoreNotFoundException; ImportNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.start_import(x_amz_target, request_options=request_options))

    async def stop_import(
        self, x_amz_target: XAmzTargetStopImportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Stops a specified import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImportNotFoundException InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_import(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncImportApiWithRawResponse:
        return self._with_raw_response


class ImportApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_import(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailImportApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetImportErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about a specific import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetImport"),
            headers=[
                param[XAmzTargetAwsCloudTrailImportApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_import_error_mapper,
            request_options=request_options,
        )

    def list_imports(
        self, x_amz_target: XAmzTargetListImportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListImportsErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information on all imports, or a select set
        of imports by ImportStatus or Destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImports"),
            headers=[
                param[XAmzTargetListImportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_imports_error_mapper,
            request_options=request_options,
        )

    def start_import(
        self, x_amz_target: XAmzTargetStartImportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartImportErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts an import of logged trail events from a source
        S3 bucket to a destination event data store. By default, CloudTrail only imports events contained in the S3
        bucket's CloudTrail prefix and the prefixes inside the CloudTrail prefix, and does not check prefixes for other
        Amazon Web Services services. If you want to import CloudTrail events contained in another prefix, you must
        include the prefix in the S3LocationUri. For more considerations about importing trail events, see
        Considerations for copying trail events in the CloudTrail User Guide. When you start a new import, the
        Destinations and ImportSource parameters are required. Before starting a new import, disable any access control
        lists (ACLs) attached to the source S3 bucket. For more information about disabling ACLs, see Controlling
        ownership of objects and disabling ACLs for your bucket. When you retry an import, the ImportID parameter is
        required. If th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartImport"),
            headers=[
                param[XAmzTargetStartImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_import_error_mapper,
            request_options=request_options,
        )

    def stop_import(
        self, x_amz_target: XAmzTargetStopImportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopImportErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Stops a specified import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopImport"),
            headers=[
                param[XAmzTargetStopImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_import_error_mapper,
            request_options=request_options,
        )


class AsyncImportApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_import(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailImportApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetImportErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about a specific import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetImport"),
            headers=[
                param[XAmzTargetAwsCloudTrailImportApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_import_error_mapper,
            request_options=request_options,
        )

    async def list_imports(
        self, x_amz_target: XAmzTargetListImportsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListImportsErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information on all imports, or a select set
        of imports by ImportStatus or Destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImports"),
            headers=[
                param[XAmzTargetListImportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_imports_error_mapper,
            request_options=request_options,
        )

    async def start_import(
        self, x_amz_target: XAmzTargetStartImportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartImportErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts an import of logged trail events from a source
        S3 bucket to a destination event data store. By default, CloudTrail only imports events contained in the S3
        bucket's CloudTrail prefix and the prefixes inside the CloudTrail prefix, and does not check prefixes for other
        Amazon Web Services services. If you want to import CloudTrail events contained in another prefix, you must
        include the prefix in the S3LocationUri. For more considerations about importing trail events, see
        Considerations for copying trail events in the CloudTrail User Guide. When you start a new import, the
        Destinations and ImportSource parameters are required. Before starting a new import, disable any access control
        lists (ACLs) attached to the source S3 bucket. For more information about disabling ACLs, see Controlling
        ownership of objects and disabling ACLs for your bucket. When you retry an import, the ImportID parameter is
        required. If th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartImport"),
            headers=[
                param[XAmzTargetStartImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_import_error_mapper,
            request_options=request_options,
        )

    async def stop_import(
        self, x_amz_target: XAmzTargetStopImportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopImportErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Stops a specified import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopImport"),
            headers=[
                param[XAmzTargetStopImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_import_error_mapper,
            request_options=request_options,
        )
