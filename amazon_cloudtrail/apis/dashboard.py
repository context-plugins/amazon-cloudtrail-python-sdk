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
from ..errors.create_dashboard_error import CreateDashboardErrorBody, create_dashboard_error_mapper
from ..errors.delete_dashboard_error import DeleteDashboardErrorBody, delete_dashboard_error_mapper
from ..errors.get_dashboard_error import GetDashboardErrorBody, get_dashboard_error_mapper
from ..errors.list_dashboards_error import ListDashboardsErrorBody, list_dashboards_error_mapper
from ..errors.update_dashboard_error import UpdateDashboardErrorBody, update_dashboard_error_mapper
from ..models.enums.x_amz_target_aws_cloud_trail_dashboard_api import XAmzTargetAwsCloudTrailDashboardApiOrStr
from ..models.enums.x_amz_target_delete_dashboard import XAmzTargetDeleteDashboardOrStr
from ..models.enums.x_amz_target_get_dashboard import XAmzTargetGetDashboardOrStr
from ..models.enums.x_amz_target_list_dashboards import XAmzTargetListDashboardsOrStr
from ..models.enums.x_amz_target_update_dashboard import XAmzTargetUpdateDashboardOrStr
from ..server.server import Server


class Dashboard:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DashboardWithRawResponse(client, server, auth)

    def create_dashboard(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailDashboardApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a custom dashboard or the Highlights
        dashboard. Custom dashboards - Custom dashboards allow you to query events in any event data store type. You can
        add up to 10 widgets to a custom dashboard. You can manually refresh a custom dashboard, or you can set a
        refresh schedule. Highlights dashboard - You can create the Highlights dashboard to see a summary of key user
        activities and API usage across all your event data stores. CloudTrail Lake manages the Highlights dashboard and
        refreshes the dashboard every 6 hours. To create the Highlights dashboard, you must set and enable a refresh
        schedule. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled refresh.
        CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide permissions,
        run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For more inform

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreNotFoundException InactiveEventDataStoreException;
                InsufficientEncryptionPolicyException; InvalidQueryStatementException; InvalidTagParameterException;
                ServiceQuotaExceededException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_dashboard(x_amz_target, request_options=request_options))

    def delete_dashboard(
        self, x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Deletes the specified dashboard. You cannot delete a
        dashboard that has termination protection enabled.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException; UnsupportedOperationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_dashboard(x_amz_target, request_options=request_options))

    def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns the specified dashboard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_dashboard(x_amz_target, request_options=request_options))

    def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about all dashboards in the
        account, in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_dashboards(x_amz_target, request_options=request_options))

    def update_dashboard(
        self, x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates the specified dashboard. To set a refresh
        schedule, CloudTrail must be granted permissions to run the StartDashboardRefresh operation to refresh the
        dashboard on your behalf. To provide permissions, run the PutResourcePolicy operation to attach a resource-based
        policy to the dashboard. For more information, see Resource-based policy example for a dashboard in the
        CloudTrail User Guide. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled
        refresh. CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide
        permissions, run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For
        more information, see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreNotFoundException InactiveEventDataStoreException;
                InsufficientEncryptionPolicyException; InvalidQueryStatementException; ResourceNotFoundException;
                ServiceQuotaExceededException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_dashboard(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DashboardWithRawResponse:
        return self._with_raw_response


class AsyncDashboard:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDashboardWithRawResponse(client, server, auth)

    async def create_dashboard(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailDashboardApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a custom dashboard or the Highlights
        dashboard. Custom dashboards - Custom dashboards allow you to query events in any event data store type. You can
        add up to 10 widgets to a custom dashboard. You can manually refresh a custom dashboard, or you can set a
        refresh schedule. Highlights dashboard - You can create the Highlights dashboard to see a summary of key user
        activities and API usage across all your event data stores. CloudTrail Lake manages the Highlights dashboard and
        refreshes the dashboard every 6 hours. To create the Highlights dashboard, you must set and enable a refresh
        schedule. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled refresh.
        CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide permissions,
        run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For more inform

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreNotFoundException InactiveEventDataStoreException;
                InsufficientEncryptionPolicyException; InvalidQueryStatementException; InvalidTagParameterException;
                ServiceQuotaExceededException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_dashboard(x_amz_target, request_options=request_options))

    async def delete_dashboard(
        self, x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Deletes the specified dashboard. You cannot delete a
        dashboard that has termination protection enabled.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException; UnsupportedOperationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_dashboard(x_amz_target, request_options=request_options))

    async def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns the specified dashboard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_dashboard(x_amz_target, request_options=request_options))

    async def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about all dashboards in the
        account, in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_dashboards(x_amz_target, request_options=request_options))

    async def update_dashboard(
        self, x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates the specified dashboard. To set a refresh
        schedule, CloudTrail must be granted permissions to run the StartDashboardRefresh operation to refresh the
        dashboard on your behalf. To provide permissions, run the PutResourcePolicy operation to attach a resource-based
        policy to the dashboard. For more information, see Resource-based policy example for a dashboard in the
        CloudTrail User Guide. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled
        refresh. CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide
        permissions, run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For
        more information, see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreNotFoundException InactiveEventDataStoreException;
                InsufficientEncryptionPolicyException; InvalidQueryStatementException; ResourceNotFoundException;
                ServiceQuotaExceededException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_dashboard(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDashboardWithRawResponse:
        return self._with_raw_response


class DashboardWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dashboard(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailDashboardApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDashboardErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a custom dashboard or the Highlights
        dashboard. Custom dashboards - Custom dashboards allow you to query events in any event data store type. You can
        add up to 10 widgets to a custom dashboard. You can manually refresh a custom dashboard, or you can set a
        refresh schedule. Highlights dashboard - You can create the Highlights dashboard to see a summary of key user
        activities and API usage across all your event data stores. CloudTrail Lake manages the Highlights dashboard and
        refreshes the dashboard every 6 hours. To create the Highlights dashboard, you must set and enable a refresh
        schedule. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled refresh.
        CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide permissions,
        run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For more inform

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDashboard"),
            headers=[
                param[XAmzTargetAwsCloudTrailDashboardApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_dashboard_error_mapper,
            request_options=request_options,
        )

    def delete_dashboard(
        self, x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDashboardErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Deletes the specified dashboard. You cannot delete a
        dashboard that has termination protection enabled.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDashboard"),
            headers=[
                param[XAmzTargetDeleteDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_dashboard_error_mapper,
            request_options=request_options,
        )

    def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDashboardErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns the specified dashboard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDashboard"),
            headers=[
                param[XAmzTargetGetDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_dashboard_error_mapper,
            request_options=request_options,
        )

    def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDashboardsErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about all dashboards in the
        account, in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDashboards"),
            headers=[
                param[XAmzTargetListDashboardsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_dashboards_error_mapper,
            request_options=request_options,
        )

    def update_dashboard(
        self, x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDashboardErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates the specified dashboard. To set a refresh
        schedule, CloudTrail must be granted permissions to run the StartDashboardRefresh operation to refresh the
        dashboard on your behalf. To provide permissions, run the PutResourcePolicy operation to attach a resource-based
        policy to the dashboard. For more information, see Resource-based policy example for a dashboard in the
        CloudTrail User Guide. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled
        refresh. CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide
        permissions, run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For
        more information, see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDashboard"),
            headers=[
                param[XAmzTargetUpdateDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_dashboard_error_mapper,
            request_options=request_options,
        )


class AsyncDashboardWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dashboard(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailDashboardApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDashboardErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a custom dashboard or the Highlights
        dashboard. Custom dashboards - Custom dashboards allow you to query events in any event data store type. You can
        add up to 10 widgets to a custom dashboard. You can manually refresh a custom dashboard, or you can set a
        refresh schedule. Highlights dashboard - You can create the Highlights dashboard to see a summary of key user
        activities and API usage across all your event data stores. CloudTrail Lake manages the Highlights dashboard and
        refreshes the dashboard every 6 hours. To create the Highlights dashboard, you must set and enable a refresh
        schedule. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled refresh.
        CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide permissions,
        run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For more inform

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDashboard"),
            headers=[
                param[XAmzTargetAwsCloudTrailDashboardApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_dashboard_error_mapper,
            request_options=request_options,
        )

    async def delete_dashboard(
        self, x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDashboardErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Deletes the specified dashboard. You cannot delete a
        dashboard that has termination protection enabled.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDashboard"),
            headers=[
                param[XAmzTargetDeleteDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_dashboard_error_mapper,
            request_options=request_options,
        )

    async def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDashboardErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns the specified dashboard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDashboard"),
            headers=[
                param[XAmzTargetGetDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_dashboard_error_mapper,
            request_options=request_options,
        )

    async def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDashboardsErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about all dashboards in the
        account, in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDashboards"),
            headers=[
                param[XAmzTargetListDashboardsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_dashboards_error_mapper,
            request_options=request_options,
        )

    async def update_dashboard(
        self, x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDashboardErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates the specified dashboard. To set a refresh
        schedule, CloudTrail must be granted permissions to run the StartDashboardRefresh operation to refresh the
        dashboard on your behalf. To provide permissions, run the PutResourcePolicy operation to attach a resource-based
        policy to the dashboard. For more information, see Resource-based policy example for a dashboard in the
        CloudTrail User Guide. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled
        refresh. CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide
        permissions, run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For
        more information, see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDashboard"),
            headers=[
                param[XAmzTargetUpdateDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_dashboard_error_mapper,
            request_options=request_options,
        )
