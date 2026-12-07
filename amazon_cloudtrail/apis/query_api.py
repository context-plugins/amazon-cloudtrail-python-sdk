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
from ..errors.cancel_query_error import CancelQueryErrorBody, cancel_query_error_mapper
from ..errors.describe_query_error import DescribeQueryErrorBody, describe_query_error_mapper
from ..errors.generate_query_error import GenerateQueryErrorBody, generate_query_error_mapper
from ..errors.list_queries_error import ListQueriesErrorBody, list_queries_error_mapper
from ..errors.start_query_error import StartQueryErrorBody, start_query_error_mapper
from ..models.enums.x_amz_target_aws_cloud_trail_query_api import XAmzTargetAwsCloudTrailQueryApiOrStr
from ..models.enums.x_amz_target_describe_query import XAmzTargetDescribeQueryOrStr
from ..models.enums.x_amz_target_generate_query import XAmzTargetGenerateQueryOrStr
from ..models.enums.x_amz_target_list_queries import XAmzTargetListQueriesOrStr
from ..models.enums.x_amz_target_start_query import XAmzTargetStartQueryOrStr
from ..server.server import Server


class QueryApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueryApiWithRawResponse(client, server, auth)

    def cancel_query(
        self, x_amz_target: XAmzTargetAwsCloudTrailQueryApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Cancels a query if the query is not in a terminated
        state, such as CANCELLED, FAILED, TIMED_OUT, or FINISHED. You must specify an ARN value for EventDataStore. The
        ID of the query that you want to cancel is also required. When you run CancelQuery, the query status might show
        as CANCELLED even if the operation is not yet finished.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InactiveQueryException; InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException EventDataStoreNotFoundException; QueryIdNotFoundException
                NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_query(x_amz_target, request_options=request_options))

    def describe_query(
        self, x_amz_target: XAmzTargetDescribeQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns metadata about a query, including query run
        time in milliseconds, number of events scanned and matched, and query status. If the query results were
        delivered to an S3 bucket, the response also provides the S3 URI and the delivery status. You must specify
        either QueryId or QueryAlias. Specifying the QueryAlias parameter returns information about the last query run
        for the alias. You can provide RefreshId along with QueryAlias to view the query results of a dashboard query
        for the specified RefreshId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InactiveEventDataStoreException; InvalidParameterException;
                OperationNotPermittedException; UnsupportedOperationException EventDataStoreNotFoundException;
                QueryIdNotFoundException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_query(x_amz_target, request_options=request_options))

    def generate_query(
        self, x_amz_target: XAmzTargetGenerateQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Generates a query from a natural language prompt.
        This operation uses generative artificial intelligence (generative AI) to produce a ready-to-use SQL query from
        the prompt. The prompt can be a question or a statement about the event data in your event data store. For
        example, you can enter prompts like "What are my top errors in the past month?" and “Give me a list of users
        that used SNS.” The prompt must be in English. For information about limitations, permissions, and supported
        Regions, see Create CloudTrail Lake queries from natural language prompts in the CloudTrail user guide. Do not
        include any personally identifying, confidential, or sensitive information in your prompts. This feature uses
        generative AI large language models (LLMs); we recommend double-checking the LLM response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; GenerateResponseException; InactiveEventDataStoreException;
                InvalidParameterException; OperationNotPermittedException; UnsupportedOperationException
                EventDataStoreNotFoundException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.generate_query(x_amz_target, request_options=request_options))

    def list_queries(
        self, x_amz_target: XAmzTargetListQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns a list of queries and query statuses for the
        past seven days. You must specify an ARN value for EventDataStore. Optionally, to shorten the list of results,
        you can specify a time range, formatted as timestamps, by adding StartTime and EndTime parameters, and a
        QueryStatus value. Valid values for QueryStatus include QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or
        CANCELLED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InactiveEventDataStoreException; InvalidDateRangeException;
                InvalidMaxResultsException; InvalidNextTokenException; InvalidParameterException;
                InvalidQueryStatusException; OperationNotPermittedException; UnsupportedOperationException
                EventDataStoreNotFoundException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_queries(x_amz_target, request_options=request_options))

    def start_query(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts a CloudTrail Lake query. Use the
        QueryStatement parameter to provide your SQL query, enclosed in single quotation marks. Use the optional
        DeliveryS3Uri parameter to deliver the query results to an S3 bucket. StartQuery requires you specify either the
        QueryStatement parameter, or a QueryAlias and any QueryParameters. In the current release, the QueryAlias and
        QueryParameters parameters are used only for the queries that populate the CloudTrail Lake dashboards.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InsufficientEncryptionPolicyException; InvalidParameterException; InvalidQueryStatementException;
                InvalidS3BucketNameException; InvalidS3PrefixException; OperationNotPermittedException;
                UnsupportedOperationException EventDataStoreNotFoundException; S3BucketDoesNotExistException
                InsufficientS3BucketPolicyException; NoManagementAccountSLRExistsException MaxConcurrentQueriesException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_query(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> QueryApiWithRawResponse:
        return self._with_raw_response


class AsyncQueryApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueryApiWithRawResponse(client, server, auth)

    async def cancel_query(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailQueryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Cancels a query if the query is not in a terminated
        state, such as CANCELLED, FAILED, TIMED_OUT, or FINISHED. You must specify an ARN value for EventDataStore. The
        ID of the query that you want to cancel is also required. When you run CancelQuery, the query status might show
        as CANCELLED even if the operation is not yet finished.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InactiveQueryException; InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException EventDataStoreNotFoundException; QueryIdNotFoundException
                NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_query(x_amz_target, request_options=request_options))

    async def describe_query(
        self, x_amz_target: XAmzTargetDescribeQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns metadata about a query, including query run
        time in milliseconds, number of events scanned and matched, and query status. If the query results were
        delivered to an S3 bucket, the response also provides the S3 URI and the delivery status. You must specify
        either QueryId or QueryAlias. Specifying the QueryAlias parameter returns information about the last query run
        for the alias. You can provide RefreshId along with QueryAlias to view the query results of a dashboard query
        for the specified RefreshId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InactiveEventDataStoreException; InvalidParameterException;
                OperationNotPermittedException; UnsupportedOperationException EventDataStoreNotFoundException;
                QueryIdNotFoundException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_query(x_amz_target, request_options=request_options))

    async def generate_query(
        self, x_amz_target: XAmzTargetGenerateQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Generates a query from a natural language prompt.
        This operation uses generative artificial intelligence (generative AI) to produce a ready-to-use SQL query from
        the prompt. The prompt can be a question or a statement about the event data in your event data store. For
        example, you can enter prompts like "What are my top errors in the past month?" and “Give me a list of users
        that used SNS.” The prompt must be in English. For information about limitations, permissions, and supported
        Regions, see Create CloudTrail Lake queries from natural language prompts in the CloudTrail user guide. Do not
        include any personally identifying, confidential, or sensitive information in your prompts. This feature uses
        generative AI large language models (LLMs); we recommend double-checking the LLM response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; GenerateResponseException; InactiveEventDataStoreException;
                InvalidParameterException; OperationNotPermittedException; UnsupportedOperationException
                EventDataStoreNotFoundException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.generate_query(x_amz_target, request_options=request_options))

    async def list_queries(
        self, x_amz_target: XAmzTargetListQueriesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns a list of queries and query statuses for the
        past seven days. You must specify an ARN value for EventDataStore. Optionally, to shorten the list of results,
        you can specify a time range, formatted as timestamps, by adding StartTime and EndTime parameters, and a
        QueryStatus value. Valid values for QueryStatus include QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or
        CANCELLED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InactiveEventDataStoreException; InvalidDateRangeException;
                InvalidMaxResultsException; InvalidNextTokenException; InvalidParameterException;
                InvalidQueryStatusException; OperationNotPermittedException; UnsupportedOperationException
                EventDataStoreNotFoundException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_queries(x_amz_target, request_options=request_options))

    async def start_query(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts a CloudTrail Lake query. Use the
        QueryStatement parameter to provide your SQL query, enclosed in single quotation marks. Use the optional
        DeliveryS3Uri parameter to deliver the query results to an S3 bucket. StartQuery requires you specify either the
        QueryStatement parameter, or a QueryAlias and any QueryParameters. In the current release, the QueryAlias and
        QueryParameters parameters are used only for the queries that populate the CloudTrail Lake dashboards.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InsufficientEncryptionPolicyException; InvalidParameterException; InvalidQueryStatementException;
                InvalidS3BucketNameException; InvalidS3PrefixException; OperationNotPermittedException;
                UnsupportedOperationException EventDataStoreNotFoundException; S3BucketDoesNotExistException
                InsufficientS3BucketPolicyException; NoManagementAccountSLRExistsException MaxConcurrentQueriesException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_query(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncQueryApiWithRawResponse:
        return self._with_raw_response


class QueryApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_query(
        self, x_amz_target: XAmzTargetAwsCloudTrailQueryApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CancelQueryErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Cancels a query if the query is not in a terminated
        state, such as CANCELLED, FAILED, TIMED_OUT, or FINISHED. You must specify an ARN value for EventDataStore. The
        ID of the query that you want to cancel is also required. When you run CancelQuery, the query status might show
        as CANCELLED even if the operation is not yet finished.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelQuery"),
            headers=[
                param[XAmzTargetAwsCloudTrailQueryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_query_error_mapper,
            request_options=request_options,
        )

    def describe_query(
        self, x_amz_target: XAmzTargetDescribeQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeQueryErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns metadata about a query, including query run
        time in milliseconds, number of events scanned and matched, and query status. If the query results were
        delivered to an S3 bucket, the response also provides the S3 URI and the delivery status. You must specify
        either QueryId or QueryAlias. Specifying the QueryAlias parameter returns information about the last query run
        for the alias. You can provide RefreshId along with QueryAlias to view the query results of a dashboard query
        for the specified RefreshId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQuery"),
            headers=[
                param[XAmzTargetDescribeQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_query_error_mapper,
            request_options=request_options,
        )

    def generate_query(
        self, x_amz_target: XAmzTargetGenerateQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateQueryErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Generates a query from a natural language prompt.
        This operation uses generative artificial intelligence (generative AI) to produce a ready-to-use SQL query from
        the prompt. The prompt can be a question or a statement about the event data in your event data store. For
        example, you can enter prompts like "What are my top errors in the past month?" and “Give me a list of users
        that used SNS.” The prompt must be in English. For information about limitations, permissions, and supported
        Regions, see Create CloudTrail Lake queries from natural language prompts in the CloudTrail user guide. Do not
        include any personally identifying, confidential, or sensitive information in your prompts. This feature uses
        generative AI large language models (LLMs); we recommend double-checking the LLM response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateQuery"),
            headers=[
                param[XAmzTargetGenerateQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_query_error_mapper,
            request_options=request_options,
        )

    def list_queries(
        self, x_amz_target: XAmzTargetListQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListQueriesErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns a list of queries and query statuses for the
        past seven days. You must specify an ARN value for EventDataStore. Optionally, to shorten the list of results,
        you can specify a time range, formatted as timestamps, by adding StartTime and EndTime parameters, and a
        QueryStatus value. Valid values for QueryStatus include QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or
        CANCELLED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListQueries"),
            headers=[
                param[XAmzTargetListQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_queries_error_mapper,
            request_options=request_options,
        )

    def start_query(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartQueryErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts a CloudTrail Lake query. Use the
        QueryStatement parameter to provide your SQL query, enclosed in single quotation marks. Use the optional
        DeliveryS3Uri parameter to deliver the query results to an S3 bucket. StartQuery requires you specify either the
        QueryStatement parameter, or a QueryAlias and any QueryParameters. In the current release, the QueryAlias and
        QueryParameters parameters are used only for the queries that populate the CloudTrail Lake dashboards.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartQuery"),
            headers=[
                param[XAmzTargetStartQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_query_error_mapper,
            request_options=request_options,
        )


class AsyncQueryApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_query(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailQueryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelQueryErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Cancels a query if the query is not in a terminated
        state, such as CANCELLED, FAILED, TIMED_OUT, or FINISHED. You must specify an ARN value for EventDataStore. The
        ID of the query that you want to cancel is also required. When you run CancelQuery, the query status might show
        as CANCELLED even if the operation is not yet finished.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelQuery"),
            headers=[
                param[XAmzTargetAwsCloudTrailQueryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_query_error_mapper,
            request_options=request_options,
        )

    async def describe_query(
        self, x_amz_target: XAmzTargetDescribeQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeQueryErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns metadata about a query, including query run
        time in milliseconds, number of events scanned and matched, and query status. If the query results were
        delivered to an S3 bucket, the response also provides the S3 URI and the delivery status. You must specify
        either QueryId or QueryAlias. Specifying the QueryAlias parameter returns information about the last query run
        for the alias. You can provide RefreshId along with QueryAlias to view the query results of a dashboard query
        for the specified RefreshId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQuery"),
            headers=[
                param[XAmzTargetDescribeQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_query_error_mapper,
            request_options=request_options,
        )

    async def generate_query(
        self, x_amz_target: XAmzTargetGenerateQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateQueryErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Generates a query from a natural language prompt.
        This operation uses generative artificial intelligence (generative AI) to produce a ready-to-use SQL query from
        the prompt. The prompt can be a question or a statement about the event data in your event data store. For
        example, you can enter prompts like "What are my top errors in the past month?" and “Give me a list of users
        that used SNS.” The prompt must be in English. For information about limitations, permissions, and supported
        Regions, see Create CloudTrail Lake queries from natural language prompts in the CloudTrail user guide. Do not
        include any personally identifying, confidential, or sensitive information in your prompts. This feature uses
        generative AI large language models (LLMs); we recommend double-checking the LLM response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateQuery"),
            headers=[
                param[XAmzTargetGenerateQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_query_error_mapper,
            request_options=request_options,
        )

    async def list_queries(
        self, x_amz_target: XAmzTargetListQueriesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListQueriesErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns a list of queries and query statuses for the
        past seven days. You must specify an ARN value for EventDataStore. Optionally, to shorten the list of results,
        you can specify a time range, formatted as timestamps, by adding StartTime and EndTime parameters, and a
        QueryStatus value. Valid values for QueryStatus include QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or
        CANCELLED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListQueries"),
            headers=[
                param[XAmzTargetListQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_queries_error_mapper,
            request_options=request_options,
        )

    async def start_query(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartQueryErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts a CloudTrail Lake query. Use the
        QueryStatement parameter to provide your SQL query, enclosed in single quotation marks. Use the optional
        DeliveryS3Uri parameter to deliver the query results to an S3 bucket. StartQuery requires you specify either the
        QueryStatement parameter, or a QueryAlias and any QueryParameters. In the current release, the QueryAlias and
        QueryParameters parameters are used only for the queries that populate the CloudTrail Lake dashboards.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartQuery"),
            headers=[
                param[XAmzTargetStartQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_query_error_mapper,
            request_options=request_options,
        )
