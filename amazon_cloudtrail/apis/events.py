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
from ..errors.lookup_events_error import LookupEventsErrorBody, lookup_events_error_mapper
from ..models.enums.x_amz_target_aws_cloud_trail_events_api import XAmzTargetAwsCloudTrailEventsApiOrStr
from ..server.server import Server


class Events:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventsWithRawResponse(client, server, auth)

    def lookup_events(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Looks up management events or CloudTrail Insights events that are captured by CloudTrail. You can look up
        events that occurred in a Region within the last 90 days. LookupEvents returns recent Insights events for trails
        that enable Insights. To view Insights events for an event data store, you can run queries on your Insights
        event data store, and you can also view the Lake dashboard for Insights. Lookup supports the following
        attributes for management events: Amazon Web Services access key Event ID Event name Event source Read only
        Resource name Resource type User name Lookup supports the following attributes for Insights events: Event ID
        Event name Event source All attributes are optional. The default number of results returned is 50, with a
        maximum of 50 possible. The response includes a token that you can use to get the next page of results. The rate
        of lookup requests is limited to two per second, per account, per Region. If this limit is exceeded, a
        throttling error occurs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEventCategoryException; InvalidLookupAttributesException; InvalidMaxResultsException;
                InvalidNextTokenException; InvalidTimeRangeException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.lookup_events(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EventsWithRawResponse:
        return self._with_raw_response


class AsyncEvents:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventsWithRawResponse(client, server, auth)

    async def lookup_events(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Looks up management events or CloudTrail Insights events that are captured by CloudTrail. You can look up
        events that occurred in a Region within the last 90 days. LookupEvents returns recent Insights events for trails
        that enable Insights. To view Insights events for an event data store, you can run queries on your Insights
        event data store, and you can also view the Lake dashboard for Insights. Lookup supports the following
        attributes for management events: Amazon Web Services access key Event ID Event name Event source Read only
        Resource name Resource type User name Lookup supports the following attributes for Insights events: Event ID
        Event name Event source All attributes are optional. The default number of results returned is 50, with a
        maximum of 50 possible. The response includes a token that you can use to get the next page of results. The rate
        of lookup requests is limited to two per second, per account, per Region. If this limit is exceeded, a
        throttling error occurs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEventCategoryException; InvalidLookupAttributesException; InvalidMaxResultsException;
                InvalidNextTokenException; InvalidTimeRangeException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.lookup_events(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventsWithRawResponse:
        return self._with_raw_response


class EventsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def lookup_events(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, LookupEventsErrorBody]:
        """Looks up management events or CloudTrail Insights events that are captured by CloudTrail. You can look up
        events that occurred in a Region within the last 90 days. LookupEvents returns recent Insights events for trails
        that enable Insights. To view Insights events for an event data store, you can run queries on your Insights
        event data store, and you can also view the Lake dashboard for Insights. Lookup supports the following
        attributes for management events: Amazon Web Services access key Event ID Event name Event source Read only
        Resource name Resource type User name Lookup supports the following attributes for Insights events: Event ID
        Event name Event source All attributes are optional. The default number of results returned is 50, with a
        maximum of 50 possible. The response includes a token that you can use to get the next page of results. The rate
        of lookup requests is limited to two per second, per account, per Region. If this limit is exceeded, a
        throttling error occurs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#LookupEvents"),
            headers=[
                param[XAmzTargetAwsCloudTrailEventsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=lookup_events_error_mapper,
            request_options=request_options,
        )


class AsyncEventsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def lookup_events(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, LookupEventsErrorBody]:
        """Looks up management events or CloudTrail Insights events that are captured by CloudTrail. You can look up
        events that occurred in a Region within the last 90 days. LookupEvents returns recent Insights events for trails
        that enable Insights. To view Insights events for an event data store, you can run queries on your Insights
        event data store, and you can also view the Lake dashboard for Insights. Lookup supports the following
        attributes for management events: Amazon Web Services access key Event ID Event name Event source Read only
        Resource name Resource type User name Lookup supports the following attributes for Insights events: Event ID
        Event name Event source All attributes are optional. The default number of results returned is 50, with a
        maximum of 50 possible. The response includes a token that you can use to get the next page of results. The rate
        of lookup requests is limited to two per second, per account, per Region. If this limit is exceeded, a
        throttling error occurs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#LookupEvents"),
            headers=[
                param[XAmzTargetAwsCloudTrailEventsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=lookup_events_error_mapper,
            request_options=request_options,
        )
