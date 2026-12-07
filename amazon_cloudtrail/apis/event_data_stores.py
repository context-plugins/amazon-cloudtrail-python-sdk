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
from ..errors.create_event_data_store_error import CreateEventDataStoreErrorBody, create_event_data_store_error_mapper
from ..errors.delete_event_data_store_error import DeleteEventDataStoreErrorBody, delete_event_data_store_error_mapper
from ..errors.get_event_data_store_error import GetEventDataStoreErrorBody, get_event_data_store_error_mapper
from ..errors.list_event_data_stores_error import ListEventDataStoresErrorBody, list_event_data_stores_error_mapper
from ..errors.restore_event_data_store_error import (
    RestoreEventDataStoreErrorBody,
    restore_event_data_store_error_mapper,
)
from ..errors.update_event_data_store_error import UpdateEventDataStoreErrorBody, update_event_data_store_error_mapper
from ..models.enums.x_amz_target_aws_cloud_trail_event_data_stores_api import (
    XAmzTargetAwsCloudTrailEventDataStoresApiOrStr,
)
from ..models.enums.x_amz_target_delete_event_data_store import XAmzTargetDeleteEventDataStoreOrStr
from ..models.enums.x_amz_target_get_event_data_store import XAmzTargetGetEventDataStoreOrStr
from ..models.enums.x_amz_target_list_event_data_stores import XAmzTargetListEventDataStoresOrStr
from ..models.enums.x_amz_target_restore_event_data_store import XAmzTargetRestoreEventDataStoreOrStr
from ..models.enums.x_amz_target_update_event_data_store import XAmzTargetUpdateEventDataStoreOrStr
from ..server.server import Server


class EventDataStores:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventDataStoresWithRawResponse(client, server, auth)

    def create_event_data_store(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventDataStoresApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a new event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; EventDataStoreAlreadyExistsException;
                EventDataStoreMaxLimitExceededException; InsufficientDependencyServiceAccessPermissionException;
                InsufficientEncryptionPolicyException; InvalidEventSelectorsException; InvalidKmsKeyIdException;
                InvalidParameterException; InvalidTagParameterException; KmsException; KmsKeyNotFoundException;
                NotOrganizationMasterAccountException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException ConflictException
                NoManagementAccountSLRExistsException OrganizationsNotInUseException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_event_data_store(x_amz_target, request_options=request_options))

    def delete_event_data_store(
        self, x_amz_target: XAmzTargetDeleteEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Disables the event data store specified by
        EventDataStore, which accepts an event data store ARN. After you run DeleteEventDataStore, the event data store
        enters a PENDING_DELETION state, and is automatically deleted after a wait period of seven days.
        TerminationProtectionEnabled must be set to False on the event data store and the FederationStatus must be
        DISABLED. You cannot delete an event data store if TerminationProtectionEnabled is True or the FederationStatus
        is ENABLED. After you run DeleteEventDataStore on an event data store, you cannot run ListQueries,
        DescribeQuery, or GetQueryResults on queries that are using an event data store in a PENDING_DELETION state. An
        event data store in the PENDING_DELETION state does not incur costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelExistsForEDSException; EventDataStoreARNInvalidException;
                EventDataStoreFederationEnabledException; EventDataStoreHasOngoingImportException;
                EventDataStoreTerminationProtectedException; InactiveEventDataStoreException;
                InsufficientDependencyServiceAccessPermissionException; InvalidParameterException;
                NotOrganizationMasterAccountException; OperationNotPermittedException; UnsupportedOperationException
                ConflictException EventDataStoreNotFoundException NoManagementAccountSLRExistsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_event_data_store(x_amz_target, request_options=request_options))

    def get_event_data_store(
        self, x_amz_target: XAmzTargetGetEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about an event data store
        specified as either an ARN or the ID portion of the ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException EventDataStoreNotFoundException NoManagementAccountSLRExistsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_event_data_store(x_amz_target, request_options=request_options))

    def list_event_data_stores(
        self, x_amz_target: XAmzTargetListEventDataStoresOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about all event data stores in
        the account, in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidMaxResultsException; InvalidNextTokenException; OperationNotPermittedException;
                UnsupportedOperationException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_event_data_stores(x_amz_target, request_options=request_options))

    def restore_event_data_store(
        self, x_amz_target: XAmzTargetRestoreEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Restores a deleted event data store specified by
        EventDataStore, which accepts an event data store ARN. You can only restore a deleted event data store within
        the seven-day wait period after deletion. Restoring an event data store can take several minutes, depending on
        the size of the event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; EventDataStoreARNInvalidException;
                EventDataStoreMaxLimitExceededException; InsufficientDependencyServiceAccessPermissionException;
                InvalidEventDataStoreStatusException; InvalidParameterException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; OrganizationNotInAllFeaturesModeException; UnsupportedOperationException
                EventDataStoreNotFoundException; OrganizationsNotInUseException NoManagementAccountSLRExistsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.restore_event_data_store(x_amz_target, request_options=request_options))

    def update_event_data_store(
        self, x_amz_target: XAmzTargetUpdateEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates an event data store. The required
        EventDataStore value is an ARN or the ID portion of the ARN. Other parameters are optional, but at least one
        optional parameter must be specified, or CloudTrail throws an error. RetentionPeriod is in days, and valid
        values are integers between 7 and 3653 if the BillingMode is set to EXTENDABLE_RETENTION_PRICING, or between 7
        and 2557 if BillingMode is set to FIXED_RETENTION_PRICING. By default, TerminationProtection is enabled. For
        event data stores for CloudTrail events, AdvancedEventSelectors includes or excludes management, data, or
        network activity events in your event data store. For more information about AdvancedEventSelectors, see
        AdvancedEventSelectors. For event data stores for CloudTrail Insights events, Config configuration items, Audit
        Manager evidence, or non-Amazon Web Services events, AdvancedEventSelectors includes events of that type in your
        event data s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; EventDataStoreAlreadyExistsException;
                EventDataStoreARNInvalidException; EventDataStoreHasOngoingImportException;
                InactiveEventDataStoreException; InsufficientDependencyServiceAccessPermissionException;
                InsufficientEncryptionPolicyException; InvalidEventSelectorsException; InvalidInsightSelectorsException;
                InvalidKmsKeyIdException; InvalidParameterException; KmsException; KmsKeyNotFoundException;
                NotOrganizationMasterAccountException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException ConflictException
                EventDataStoreNotFoundException; OrganizationsNotInUseException NoManagementAccountSLRExistsException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_event_data_store(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EventDataStoresWithRawResponse:
        return self._with_raw_response


class AsyncEventDataStores:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventDataStoresWithRawResponse(client, server, auth)

    async def create_event_data_store(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventDataStoresApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a new event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; EventDataStoreAlreadyExistsException;
                EventDataStoreMaxLimitExceededException; InsufficientDependencyServiceAccessPermissionException;
                InsufficientEncryptionPolicyException; InvalidEventSelectorsException; InvalidKmsKeyIdException;
                InvalidParameterException; InvalidTagParameterException; KmsException; KmsKeyNotFoundException;
                NotOrganizationMasterAccountException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException ConflictException
                NoManagementAccountSLRExistsException OrganizationsNotInUseException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_event_data_store(x_amz_target, request_options=request_options)
        )

    async def delete_event_data_store(
        self,
        x_amz_target: XAmzTargetDeleteEventDataStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Disables the event data store specified by
        EventDataStore, which accepts an event data store ARN. After you run DeleteEventDataStore, the event data store
        enters a PENDING_DELETION state, and is automatically deleted after a wait period of seven days.
        TerminationProtectionEnabled must be set to False on the event data store and the FederationStatus must be
        DISABLED. You cannot delete an event data store if TerminationProtectionEnabled is True or the FederationStatus
        is ENABLED. After you run DeleteEventDataStore on an event data store, you cannot run ListQueries,
        DescribeQuery, or GetQueryResults on queries that are using an event data store in a PENDING_DELETION state. An
        event data store in the PENDING_DELETION state does not incur costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelExistsForEDSException; EventDataStoreARNInvalidException;
                EventDataStoreFederationEnabledException; EventDataStoreHasOngoingImportException;
                EventDataStoreTerminationProtectedException; InactiveEventDataStoreException;
                InsufficientDependencyServiceAccessPermissionException; InvalidParameterException;
                NotOrganizationMasterAccountException; OperationNotPermittedException; UnsupportedOperationException
                ConflictException EventDataStoreNotFoundException NoManagementAccountSLRExistsException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_event_data_store(x_amz_target, request_options=request_options)
        )

    async def get_event_data_store(
        self,
        x_amz_target: XAmzTargetGetEventDataStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about an event data store
        specified as either an ARN or the ID portion of the ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException EventDataStoreNotFoundException NoManagementAccountSLRExistsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_event_data_store(x_amz_target, request_options=request_options))

    async def list_event_data_stores(
        self,
        x_amz_target: XAmzTargetListEventDataStoresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about all event data stores in
        the account, in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidMaxResultsException; InvalidNextTokenException; OperationNotPermittedException;
                UnsupportedOperationException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_event_data_stores(x_amz_target, request_options=request_options)
        )

    async def restore_event_data_store(
        self,
        x_amz_target: XAmzTargetRestoreEventDataStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Restores a deleted event data store specified by
        EventDataStore, which accepts an event data store ARN. You can only restore a deleted event data store within
        the seven-day wait period after deletion. Restoring an event data store can take several minutes, depending on
        the size of the event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; EventDataStoreARNInvalidException;
                EventDataStoreMaxLimitExceededException; InsufficientDependencyServiceAccessPermissionException;
                InvalidEventDataStoreStatusException; InvalidParameterException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; OrganizationNotInAllFeaturesModeException; UnsupportedOperationException
                EventDataStoreNotFoundException; OrganizationsNotInUseException NoManagementAccountSLRExistsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_event_data_store(x_amz_target, request_options=request_options)
        )

    async def update_event_data_store(
        self,
        x_amz_target: XAmzTargetUpdateEventDataStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates an event data store. The required
        EventDataStore value is an ARN or the ID portion of the ARN. Other parameters are optional, but at least one
        optional parameter must be specified, or CloudTrail throws an error. RetentionPeriod is in days, and valid
        values are integers between 7 and 3653 if the BillingMode is set to EXTENDABLE_RETENTION_PRICING, or between 7
        and 2557 if BillingMode is set to FIXED_RETENTION_PRICING. By default, TerminationProtection is enabled. For
        event data stores for CloudTrail events, AdvancedEventSelectors includes or excludes management, data, or
        network activity events in your event data store. For more information about AdvancedEventSelectors, see
        AdvancedEventSelectors. For event data stores for CloudTrail Insights events, Config configuration items, Audit
        Manager evidence, or non-Amazon Web Services events, AdvancedEventSelectors includes events of that type in your
        event data s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailAccessNotEnabledException; EventDataStoreAlreadyExistsException;
                EventDataStoreARNInvalidException; EventDataStoreHasOngoingImportException;
                InactiveEventDataStoreException; InsufficientDependencyServiceAccessPermissionException;
                InsufficientEncryptionPolicyException; InvalidEventSelectorsException; InvalidInsightSelectorsException;
                InvalidKmsKeyIdException; InvalidParameterException; KmsException; KmsKeyNotFoundException;
                NotOrganizationMasterAccountException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException ConflictException
                EventDataStoreNotFoundException; OrganizationsNotInUseException NoManagementAccountSLRExistsException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_event_data_store(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEventDataStoresWithRawResponse:
        return self._with_raw_response


class EventDataStoresWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_event_data_store(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventDataStoresApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a new event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEventDataStore"),
            headers=[
                param[XAmzTargetAwsCloudTrailEventDataStoresApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_event_data_store_error_mapper,
            request_options=request_options,
        )

    def delete_event_data_store(
        self, x_amz_target: XAmzTargetDeleteEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Disables the event data store specified by
        EventDataStore, which accepts an event data store ARN. After you run DeleteEventDataStore, the event data store
        enters a PENDING_DELETION state, and is automatically deleted after a wait period of seven days.
        TerminationProtectionEnabled must be set to False on the event data store and the FederationStatus must be
        DISABLED. You cannot delete an event data store if TerminationProtectionEnabled is True or the FederationStatus
        is ENABLED. After you run DeleteEventDataStore on an event data store, you cannot run ListQueries,
        DescribeQuery, or GetQueryResults on queries that are using an event data store in a PENDING_DELETION state. An
        event data store in the PENDING_DELETION state does not incur costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventDataStore"),
            headers=[
                param[XAmzTargetDeleteEventDataStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_event_data_store_error_mapper,
            request_options=request_options,
        )

    def get_event_data_store(
        self, x_amz_target: XAmzTargetGetEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about an event data store
        specified as either an ARN or the ID portion of the ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventDataStore"),
            headers=[
                param[XAmzTargetGetEventDataStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_event_data_store_error_mapper,
            request_options=request_options,
        )

    def list_event_data_stores(
        self, x_amz_target: XAmzTargetListEventDataStoresOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEventDataStoresErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about all event data stores in
        the account, in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEventDataStores"),
            headers=[
                param[XAmzTargetListEventDataStoresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_event_data_stores_error_mapper,
            request_options=request_options,
        )

    def restore_event_data_store(
        self, x_amz_target: XAmzTargetRestoreEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RestoreEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Restores a deleted event data store specified by
        EventDataStore, which accepts an event data store ARN. You can only restore a deleted event data store within
        the seven-day wait period after deletion. Restoring an event data store can take several minutes, depending on
        the size of the event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreEventDataStore"),
            headers=[
                param[XAmzTargetRestoreEventDataStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=restore_event_data_store_error_mapper,
            request_options=request_options,
        )

    def update_event_data_store(
        self, x_amz_target: XAmzTargetUpdateEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates an event data store. The required
        EventDataStore value is an ARN or the ID portion of the ARN. Other parameters are optional, but at least one
        optional parameter must be specified, or CloudTrail throws an error. RetentionPeriod is in days, and valid
        values are integers between 7 and 3653 if the BillingMode is set to EXTENDABLE_RETENTION_PRICING, or between 7
        and 2557 if BillingMode is set to FIXED_RETENTION_PRICING. By default, TerminationProtection is enabled. For
        event data stores for CloudTrail events, AdvancedEventSelectors includes or excludes management, data, or
        network activity events in your event data store. For more information about AdvancedEventSelectors, see
        AdvancedEventSelectors. For event data stores for CloudTrail Insights events, Config configuration items, Audit
        Manager evidence, or non-Amazon Web Services events, AdvancedEventSelectors includes events of that type in your
        event data s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEventDataStore"),
            headers=[
                param[XAmzTargetUpdateEventDataStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_event_data_store_error_mapper,
            request_options=request_options,
        )


class AsyncEventDataStoresWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_event_data_store(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventDataStoresApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Creates a new event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEventDataStore"),
            headers=[
                param[XAmzTargetAwsCloudTrailEventDataStoresApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_event_data_store_error_mapper,
            request_options=request_options,
        )

    async def delete_event_data_store(
        self,
        x_amz_target: XAmzTargetDeleteEventDataStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Disables the event data store specified by
        EventDataStore, which accepts an event data store ARN. After you run DeleteEventDataStore, the event data store
        enters a PENDING_DELETION state, and is automatically deleted after a wait period of seven days.
        TerminationProtectionEnabled must be set to False on the event data store and the FederationStatus must be
        DISABLED. You cannot delete an event data store if TerminationProtectionEnabled is True or the FederationStatus
        is ENABLED. After you run DeleteEventDataStore on an event data store, you cannot run ListQueries,
        DescribeQuery, or GetQueryResults on queries that are using an event data store in a PENDING_DELETION state. An
        event data store in the PENDING_DELETION state does not incur costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventDataStore"),
            headers=[
                param[XAmzTargetDeleteEventDataStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_event_data_store_error_mapper,
            request_options=request_options,
        )

    async def get_event_data_store(
        self,
        x_amz_target: XAmzTargetGetEventDataStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about an event data store
        specified as either an ARN or the ID portion of the ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventDataStore"),
            headers=[
                param[XAmzTargetGetEventDataStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_event_data_store_error_mapper,
            request_options=request_options,
        )

    async def list_event_data_stores(
        self,
        x_amz_target: XAmzTargetListEventDataStoresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEventDataStoresErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns information about all event data stores in
        the account, in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEventDataStores"),
            headers=[
                param[XAmzTargetListEventDataStoresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_event_data_stores_error_mapper,
            request_options=request_options,
        )

    async def restore_event_data_store(
        self,
        x_amz_target: XAmzTargetRestoreEventDataStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Restores a deleted event data store specified by
        EventDataStore, which accepts an event data store ARN. You can only restore a deleted event data store within
        the seven-day wait period after deletion. Restoring an event data store can take several minutes, depending on
        the size of the event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreEventDataStore"),
            headers=[
                param[XAmzTargetRestoreEventDataStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=restore_event_data_store_error_mapper,
            request_options=request_options,
        )

    async def update_event_data_store(
        self,
        x_amz_target: XAmzTargetUpdateEventDataStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEventDataStoreErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Updates an event data store. The required
        EventDataStore value is an ARN or the ID portion of the ARN. Other parameters are optional, but at least one
        optional parameter must be specified, or CloudTrail throws an error. RetentionPeriod is in days, and valid
        values are integers between 7 and 3653 if the BillingMode is set to EXTENDABLE_RETENTION_PRICING, or between 7
        and 2557 if BillingMode is set to FIXED_RETENTION_PRICING. By default, TerminationProtection is enabled. For
        event data stores for CloudTrail events, AdvancedEventSelectors includes or excludes management, data, or
        network activity events in your event data store. For more information about AdvancedEventSelectors, see
        AdvancedEventSelectors. For event data stores for CloudTrail Insights events, Config configuration items, Audit
        Manager evidence, or non-Amazon Web Services events, AdvancedEventSelectors includes events of that type in your
        event data s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEventDataStore"),
            headers=[
                param[XAmzTargetUpdateEventDataStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_event_data_store_error_mapper,
            request_options=request_options,
        )
