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
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.deregister_organization_delegated_admin_error import (
    DeregisterOrganizationDelegatedAdminErrorBody,
    deregister_organization_delegated_admin_error_mapper,
)
from ..errors.disable_federation_error import DisableFederationErrorBody, disable_federation_error_mapper
from ..errors.enable_federation_error import EnableFederationErrorBody, enable_federation_error_mapper
from ..errors.get_event_configuration_error import GetEventConfigurationErrorBody, get_event_configuration_error_mapper
from ..errors.get_event_selectors_error import GetEventSelectorsErrorBody, get_event_selectors_error_mapper
from ..errors.get_insight_selectors_error import GetInsightSelectorsErrorBody, get_insight_selectors_error_mapper
from ..errors.get_query_results_error import GetQueryResultsErrorBody, get_query_results_error_mapper
from ..errors.get_trail_status_error import GetTrailStatusErrorBody, get_trail_status_error_mapper
from ..errors.list_import_failures_error import ListImportFailuresErrorBody, list_import_failures_error_mapper
from ..errors.list_insights_data_error import ListInsightsDataErrorBody, list_insights_data_error_mapper
from ..errors.list_insights_metric_data_error import (
    ListInsightsMetricDataErrorBody,
    list_insights_metric_data_error_mapper,
)
from ..errors.list_public_keys_error import ListPublicKeysErrorBody, list_public_keys_error_mapper
from ..errors.lookup_events2_error import LookupEvents2ErrorBody, lookup_events2_error_mapper
from ..errors.put_audit_events_error import PutAuditEventsErrorBody, put_audit_events_error_mapper
from ..errors.put_event_configuration_error import PutEventConfigurationErrorBody, put_event_configuration_error_mapper
from ..errors.put_event_selectors_error import PutEventSelectorsErrorBody, put_event_selectors_error_mapper
from ..errors.put_insight_selectors_error import PutInsightSelectorsErrorBody, put_insight_selectors_error_mapper
from ..errors.register_organization_delegated_admin_error import (
    RegisterOrganizationDelegatedAdminErrorBody,
    register_organization_delegated_admin_error_mapper,
)
from ..errors.search_sample_queries_error import SearchSampleQueriesErrorBody, search_sample_queries_error_mapper
from ..errors.start_dashboard_refresh_error import StartDashboardRefreshErrorBody, start_dashboard_refresh_error_mapper
from ..errors.start_event_data_store_ingestion_error import (
    StartEventDataStoreIngestionErrorBody,
    start_event_data_store_ingestion_error_mapper,
)
from ..errors.start_logging_error import StartLoggingErrorBody, start_logging_error_mapper
from ..errors.stop_event_data_store_ingestion_error import (
    StopEventDataStoreIngestionErrorBody,
    stop_event_data_store_ingestion_error_mapper,
)
from ..errors.stop_logging_error import StopLoggingErrorBody, stop_logging_error_mapper
from ..models.enums.x_amz_target_aws_cloud_trail_events_api import XAmzTargetAwsCloudTrailEventsApiOrStr
from ..models.enums.x_amz_target_deregister_organization_delegated_admin import (
    XAmzTargetDeregisterOrganizationDelegatedAdminOrStr,
)
from ..models.enums.x_amz_target_disable_federation import XAmzTargetDisableFederationOrStr
from ..models.enums.x_amz_target_enable_federation import XAmzTargetEnableFederationOrStr
from ..models.enums.x_amz_target_get_event_configuration import XAmzTargetGetEventConfigurationOrStr
from ..models.enums.x_amz_target_get_event_selectors import XAmzTargetGetEventSelectorsOrStr
from ..models.enums.x_amz_target_get_insight_selectors import XAmzTargetGetInsightSelectorsOrStr
from ..models.enums.x_amz_target_get_query_results import XAmzTargetGetQueryResultsOrStr
from ..models.enums.x_amz_target_get_trail_status import XAmzTargetGetTrailStatusOrStr
from ..models.enums.x_amz_target_list_import_failures import XAmzTargetListImportFailuresOrStr
from ..models.enums.x_amz_target_list_insights_data import XAmzTargetListInsightsDataOrStr
from ..models.enums.x_amz_target_list_insights_metric_data import XAmzTargetListInsightsMetricDataOrStr
from ..models.enums.x_amz_target_list_public_keys import XAmzTargetListPublicKeysOrStr
from ..models.enums.x_amz_target_put_event_configuration import XAmzTargetPutEventConfigurationOrStr
from ..models.enums.x_amz_target_put_event_selectors import XAmzTargetPutEventSelectorsOrStr
from ..models.enums.x_amz_target_put_insight_selectors import XAmzTargetPutInsightSelectorsOrStr
from ..models.enums.x_amz_target_register_organization_delegated_admin import (
    XAmzTargetRegisterOrganizationDelegatedAdminOrStr,
)
from ..models.enums.x_amz_target_search_sample_queries import XAmzTargetSearchSampleQueriesOrStr
from ..models.enums.x_amz_target_start_dashboard_refresh import XAmzTargetStartDashboardRefreshOrStr
from ..models.enums.x_amz_target_start_event_data_store_ingestion import XAmzTargetStartEventDataStoreIngestionOrStr
from ..models.enums.x_amz_target_start_logging import XAmzTargetStartLoggingOrStr
from ..models.enums.x_amz_target_stop_event_data_store_ingestion import XAmzTargetStopEventDataStoreIngestionOrStr
from ..models.enums.x_amz_target_stop_logging import XAmzTargetStopLoggingOrStr
from ..models.put_audit_events_request import PutAuditEventsRequest, PutAuditEventsRequestDict
from ..models.put_audit_events_response import PutAuditEventsResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def deregister_organization_delegated_admin(
        self,
        x_amz_target: XAmzTargetDeregisterOrganizationDelegatedAdminOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes CloudTrail delegated administrator permissions from a member account in an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotFoundException; OrganizationsNotInUseException AccountNotRegisteredException;
                CloudTrailAccessNotEnabledException; InsufficientDependencyServiceAccessPermissionException;
                InvalidParameterException; OperationNotPermittedException; OrganizationNotInAllFeaturesModeException;
                UnsupportedOperationException ConflictException NotOrganizationManagementAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.deregister_organization_delegated_admin(
                x_amz_target, request_options=request_options
            ),
        )

    def disable_federation(
        self, x_amz_target: XAmzTargetDisableFederationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Disables Lake query federation on the specified event
        data store. When you disable federation, CloudTrail disables the integration with Glue, Lake Formation, and
        Amazon Athena. After disabling Lake query federation, you can no longer query your event data in Amazon Athena.
        No CloudTrail Lake data is deleted when you disable federation and you can continue to run queries in CloudTrail
        Lake.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; NoManagementAccountSLRExistsException CloudTrailAccessNotEnabledException;
                ConcurrentModificationException; EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InsufficientDependencyServiceAccessPermissionException; InvalidParameterException;
                NotOrganizationMasterAccountException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException
                EventDataStoreNotFoundException; OrganizationsNotInUseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_federation(x_amz_target, request_options=request_options))

    def enable_federation(
        self, x_amz_target: XAmzTargetEnableFederationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Enables Lake query federation on the specified event
        data store. Federating an event data store lets you view the metadata associated with the event data store in
        the Glue Data Catalog and run SQL queries against your event data using Amazon Athena. The table metadata stored
        in the Glue Data Catalog lets the Athena query engine know how to find, read, and process the data that you want
        to query. When you enable Lake query federation, CloudTrail creates a managed database named aws:cloudtrail (if
        the database doesn't already exist) and a managed federated table in the Glue Data Catalog. The event data store
        ID is used for the table name. CloudTrail registers the role ARN and event data store in Lake Formation, the
        service responsible for allowing fine-grained access control of the federated resources in the Glue Data
        Catalog. For more information about Lake query federation, see Federate an event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; NoManagementAccountSLRExistsException CloudTrailAccessNotEnabledException;
                ConcurrentModificationException; EventDataStoreARNInvalidException;
                EventDataStoreFederationEnabledException; InactiveEventDataStoreException;
                InsufficientDependencyServiceAccessPermissionException; InvalidParameterException;
                NotOrganizationMasterAccountException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException
                EventDataStoreNotFoundException; OrganizationsNotInUseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_federation(x_amz_target, request_options=request_options))

    def get_event_configuration(
        self, x_amz_target: XAmzTargetGetEventConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the current event configuration settings for the specified event data store or trail. The response
        includes maximum event size configuration, the context key selectors configured for the event data store, and
        any aggregation settings configured for the trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; EventDataStoreARNInvalidException;
                InvalidEventDataStoreCategoryException; InvalidEventDataStoreStatusException;
                InvalidParameterCombinationException; InvalidParameterException; InvalidTrailNameException;
                OperationNotPermittedException; UnsupportedOperationException EventDataStoreNotFoundException;
                TrailNotFoundException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_event_configuration(x_amz_target, request_options=request_options))

    def get_event_selectors(
        self, x_amz_target: XAmzTargetGetEventSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the settings for the event selectors that you configured for your trail. The information returned
        for your event selectors includes the following: If your event selector includes read-only events, write-only
        events, or all events. This applies to management events, data events, and network activity events. If your
        event selector includes management events. If your event selector includes network activity events, the event
        sources for which you are logging network activity events. If your event selector includes data events, the
        resources on which you are logging data events. For more information about logging management, data, and network
        activity events, see the following topics in the CloudTrail User Guide: Logging management events Logging data
        events Logging network activity events

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException NoManagementAccountSLRExistsException TrailNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_event_selectors(x_amz_target, request_options=request_options))

    def get_insight_selectors(
        self, x_amz_target: XAmzTargetGetInsightSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the settings for the Insights event selectors that you configured for your trail or event data
        store. GetInsightSelectors shows if CloudTrail Insights logging is enabled and which Insights types are
        configured with corresponding event categories. If you run GetInsightSelectors on a trail or event data store
        that does not have Insights events enabled, the operation throws the exception InsightNotEnabledException
        Specify either the EventDataStore parameter to get Insights event selectors for an event data store, or the
        TrailName parameter to the get Insights event selectors for a trail. You cannot specify these parameters
        together. For more information, see Working with CloudTrail Insights in the CloudTrail User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InsightNotEnabledException; InvalidParameterCombinationException;
                InvalidParameterException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException NoManagementAccountSLRExistsException ThrottlingException
                TrailNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_insight_selectors(x_amz_target, request_options=request_options))

    def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Gets event data results of a query. You must specify
        the QueryID value returned by the StartQuery operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InsufficientEncryptionPolicyException; InvalidMaxResultsException; InvalidNextTokenException;
                InvalidParameterException; OperationNotPermittedException; UnsupportedOperationException
                EventDataStoreNotFoundException; QueryIdNotFoundException NoManagementAccountSLRExistsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_query_results(x_amz_target, request_options=request_options))

    def get_trail_status(
        self, x_amz_target: XAmzTargetGetTrailStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a JSON-formatted list of information about the specified trail. Fields include information on
        delivery errors, Amazon SNS and Amazon S3 errors, and start and stop logging times for each trail. This
        operation returns trail status from a single Region. To return trail status from all Regions, you must call the
        operation on each Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException TrailNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_trail_status(x_amz_target, request_options=request_options))

    def list_import_failures(
        self, x_amz_target: XAmzTargetListImportFailuresOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns a list of failures for the specified import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_import_failures(x_amz_target, request_options=request_options))

    def list_insights_data(
        self, x_amz_target: XAmzTargetListInsightsDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns Insights events generated on a trail that logs data events. You can list Insights events that
        occurred in a Region within the last 90 days. ListInsightsData supports the following Dimensions for Insights
        events: Event ID Event name Event source All dimensions are optional. The default number of results returned is
        50, with a maximum of 50 possible. The response includes a token that you can use to get the next page of
        results. The rate of ListInsightsData requests is limited to two per second, per account, per Region. If this
        limit is exceeded, a throttling error occurs. For data event Insights on organization trails, only the
        management account and delegated administrator accounts can call ListInsightsData. For these callers, the API
        returns Insights events only for the caller's own account. Member accounts cannot call this API on organization
        trails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationNotPermittedException; UnsupportedOperationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.list_insights_data(x_amz_target, request_options=request_options))

    def list_insights_metric_data(
        self,
        x_amz_target: XAmzTargetListInsightsMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Insights metrics data for trails that have enabled Insights. The request must include the
        EventSource, EventName, and InsightType parameters. If the InsightType is set to ApiErrorRateInsight, the
        request must also include the ErrorCode parameter. The following are the available time periods for
        ListInsightsMetricData. Each cutoff is inclusive. Data points with a period of 60 seconds (1-minute) are
        available for 15 days. Data points with a period of 300 seconds (5-minute) are available for 63 days. Data
        points with a period of 3600 seconds (1 hour) are available for 90 days. To use ListInsightsMetricData
        operation, you must have the following permissions: If ListInsightsMetricData is invoked with TrailName
        parameter, access to the ListInsightsMetricData API operation is linked to the cloudtrail:LookupEvents action
        and cloudtrail:ListInsightsData. To use this operation, you must have permissions to perform the
        cloudtrail:LookupEvents and cloudtrail:ListInsightsData action on the specific trail. If ListInsightsMetricData
        is invoked without TrailName parameter, access to the ListInsightsMetricData API operation is linked to the
        cloudtrail:LookupEvents action only. To use this o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_insights_metric_data(x_amz_target, request_options=request_options))

    def list_public_keys(
        self, x_amz_target: XAmzTargetListPublicKeysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns all public keys whose private keys were used to sign the digest files within the specified time
        range. The public key is needed to validate digest files that were signed with its corresponding private key.
        CloudTrail uses different private and public key pairs per Region. Each digest file is signed with a private key
        unique to its Region. When you validate a digest file from a specific Region, you must look in the same Region
        for its corresponding public key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidTimeRangeException; InvalidTokenException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_public_keys(x_amz_target, request_options=request_options))

    def lookup_events2(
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
        return unwrap(self._with_raw_response.lookup_events2(x_amz_target, request_options=request_options))

    def put_audit_events(
        self,
        channel_arn: str,
        *,
        external_id: str | None = None,
        body: PutAuditEventsRequest | PutAuditEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutAuditEventsResponse:
        """Ingests your application events into CloudTrail Lake. A required parameter, auditEvents, accepts the JSON
        records (also called payload) of events that you want CloudTrail to ingest. You can add up to 100 of these
        events (or up to 1 MB) per PutAuditEvents request.

        Args:
            channel_arn: The ARN or ID (the ARN suffix) of a channel.
            external_id: A unique identifier that is conditionally required when the channel's resource policy includes
                an external ID. This value can be any string, such as a passphrase or account number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelInsufficientPermission; ChannelNotFound; ChannelUnsupportedSchema; DuplicatedAuditEventId;
                InvalidChannelARN; UnsupportedOperationException ``error`` is ``ChannelInsufficientPermission |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_audit_events(
                channel_arn, external_id=external_id, body=body, request_options=request_options
            ),
        )

    def put_event_configuration(
        self, x_amz_target: XAmzTargetPutEventConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the event configuration settings for the specified event data store or trail. This operation supports
        updating the maximum event size, adding or modifying context key selectors for event data store, and configuring
        aggregation settings for the trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InsufficientDependencyServiceAccessPermissionException; InsufficientIAMAccessPermissionException;
                InvalidEventDataStoreCategoryException; InvalidEventDataStoreStatusException;
                InvalidHomeRegionException; InvalidParameterCombinationException; InvalidParameterException;
                InvalidTrailNameException; NotOrganizationMasterAccountException; OperationNotPermittedException;
                UnsupportedOperationException ConflictException EventDataStoreNotFoundException; TrailNotFoundException
                NoManagementAccountSLRExistsException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_event_configuration(x_amz_target, request_options=request_options))

    def put_event_selectors(
        self, x_amz_target: XAmzTargetPutEventSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Configures event selectors (also referred to as basic event selectors) or advanced event selectors for your
        trail. You can use either AdvancedEventSelectors or EventSelectors, but not both. If you apply
        AdvancedEventSelectors to a trail, any existing EventSelectors are overwritten. You can use
        AdvancedEventSelectors to log management events, data events for all resource types, and network activity
        events. You can use EventSelectors to log management events and data events for the following resource types:
        AWS::DynamoDB::Table AWS::Lambda::Function AWS::S3::Object You can't use EventSelectors to log network activity
        events. If you want your trail to log Insights events, be sure the event selector or advanced event selector
        enables logging of the Insights event types you want configured for your trail. For more information about
        logging Insights events, see Working with CloudTrail Insights in the CloudTrail User Guide. By default, trails
        created without specific event selectors are configured to log all read and write management events, and no data
        events or network activity events. When an event occurs in your account, CloudTrail evaluates the event
        selectors or advanced event selec

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InsufficientDependencyServiceAccessPermissionException;
                InvalidEventSelectorsException; InvalidHomeRegionException; InvalidTrailNameException;
                NotOrganizationMasterAccountException; OperationNotPermittedException; UnsupportedOperationException
                ConflictException NoManagementAccountSLRExistsException ThrottlingException TrailNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_event_selectors(x_amz_target, request_options=request_options))

    def put_insight_selectors(
        self, x_amz_target: XAmzTargetPutInsightSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lets you enable Insights event logging on specific event categories by specifying the Insights selectors that
        you want to enable on an existing trail or event data store. You also use PutInsightSelectors to turn off
        Insights event logging, by passing an empty list of Insights types. The valid Insights event types are
        ApiErrorRateInsight and ApiCallRateInsight, and valid EventCategories are Management and Data. Insights on data
        events are not supported on event data stores. For event data stores, you can only enable Insights on management
        events. To enable Insights on an event data store, you must specify the ARNs (or ID suffix of the ARNs) for the
        source event data store (EventDataStore) and the destination event data store (InsightsDestination). The source
        event data store logs management events and enables Insights. The destination event data store logs Insights
        events based upon the management event activity of the source event data store. The source and destination event
        data stores must belong to the same Amazon Web Services account. To log Insights events for a trail, you must
        specify the name (TrailName) of the CloudTrail trail for which you want to change or add Insights se

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InsufficientEncryptionPolicyException; InvalidHomeRegionException;
                InvalidInsightSelectorsException; InvalidParameterCombinationException; InvalidParameterException;
                InvalidTrailNameException; KmsException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; UnsupportedOperationException ConflictException
                InsufficientS3BucketPolicyException; NoManagementAccountSLRExistsException
                S3BucketDoesNotExistException; TrailNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_insight_selectors(x_amz_target, request_options=request_options))

    def register_organization_delegated_admin(
        self,
        x_amz_target: XAmzTargetRegisterOrganizationDelegatedAdminOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers an organization’s member account as the CloudTrail delegated administrator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotFoundException; OrganizationsNotInUseException AccountRegisteredException;
                CannotDelegateManagementAccountException; CloudTrailAccessNotEnabledException;
                DelegatedAdminAccountLimitExceededException; InsufficientDependencyServiceAccessPermissionException;
                InsufficientIAMAccessPermissionException; InvalidParameterException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException ConflictException
                NotOrganizationManagementAccountException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.register_organization_delegated_admin(x_amz_target, request_options=request_options)
        )

    def search_sample_queries(
        self, x_amz_target: XAmzTargetSearchSampleQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Searches sample queries and returns a list of sample
        queries that are sorted by relevance. To search for sample queries, provide a natural language SearchPhrase in
        English.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationNotPermittedException; UnsupportedOperationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.search_sample_queries(x_amz_target, request_options=request_options))

    def start_dashboard_refresh(
        self, x_amz_target: XAmzTargetStartDashboardRefreshOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts a refresh of the specified dashboard. Each
        time a dashboard is refreshed, CloudTrail runs queries to populate the dashboard's widgets. CloudTrail must be
        granted permissions to run the StartQuery operation on your behalf. To provide permissions, run the
        PutResourcePolicy operation to attach a resource-based policy to each event data store. For more information,
        see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreNotFoundException InactiveEventDataStoreException; ResourceNotFoundException;
                ServiceQuotaExceededException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_dashboard_refresh(x_amz_target, request_options=request_options))

    def start_event_data_store_ingestion(
        self,
        x_amz_target: XAmzTargetStartEventDataStoreIngestionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts the ingestion of live events on an event data
        store specified as either an ARN or the ID portion of the ARN. To start ingestion, the event data store Status
        must be STOPPED_INGESTION and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreARNInvalidException;
                InsufficientDependencyServiceAccessPermissionException; InvalidEventDataStoreCategoryException;
                InvalidEventDataStoreStatusException; InvalidParameterException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; UnsupportedOperationException EventDataStoreNotFoundException
                NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_event_data_store_ingestion(x_amz_target, request_options=request_options)
        )

    def start_logging(
        self, x_amz_target: XAmzTargetStartLoggingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts the recording of Amazon Web Services API calls and log file delivery for a trail. For a trail that is
        enabled in all Regions, this operation must be called from the Region in which the trail was created. This
        operation cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled
        in all Regions.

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
        return unwrap(self._with_raw_response.start_logging(x_amz_target, request_options=request_options))

    def stop_event_data_store_ingestion(
        self,
        x_amz_target: XAmzTargetStopEventDataStoreIngestionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Stops the ingestion of live events on an event data
        store specified as either an ARN or the ID portion of the ARN. To stop ingestion, the event data store Status
        must be ENABLED and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreARNInvalidException;
                InsufficientDependencyServiceAccessPermissionException; InvalidEventDataStoreCategoryException;
                InvalidEventDataStoreStatusException; InvalidParameterException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; UnsupportedOperationException EventDataStoreNotFoundException
                NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.stop_event_data_store_ingestion(x_amz_target, request_options=request_options)
        )

    def stop_logging(
        self, x_amz_target: XAmzTargetStopLoggingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Suspends the recording of Amazon Web Services API calls and log file delivery for the specified trail. Under
        most circumstances, there is no need to use this action. You can update a trail without stopping it first. This
        action is the only way to stop recording. For a trail enabled in all Regions, this operation must be called from
        the Region in which the trail was created, or an InvalidHomeRegionException will occur. This operation cannot be
        called on the shadow trails (replicated trails in other Regions) of a trail enabled in all Regions.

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
        return unwrap(self._with_raw_response.stop_logging(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def deregister_organization_delegated_admin(
        self,
        x_amz_target: XAmzTargetDeregisterOrganizationDelegatedAdminOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes CloudTrail delegated administrator permissions from a member account in an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotFoundException; OrganizationsNotInUseException AccountNotRegisteredException;
                CloudTrailAccessNotEnabledException; InsufficientDependencyServiceAccessPermissionException;
                InvalidParameterException; OperationNotPermittedException; OrganizationNotInAllFeaturesModeException;
                UnsupportedOperationException ConflictException NotOrganizationManagementAccountException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_organization_delegated_admin(
                x_amz_target, request_options=request_options
            ),
        )

    async def disable_federation(
        self,
        x_amz_target: XAmzTargetDisableFederationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Disables Lake query federation on the specified event
        data store. When you disable federation, CloudTrail disables the integration with Glue, Lake Formation, and
        Amazon Athena. After disabling Lake query federation, you can no longer query your event data in Amazon Athena.
        No CloudTrail Lake data is deleted when you disable federation and you can continue to run queries in CloudTrail
        Lake.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; NoManagementAccountSLRExistsException CloudTrailAccessNotEnabledException;
                ConcurrentModificationException; EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InsufficientDependencyServiceAccessPermissionException; InvalidParameterException;
                NotOrganizationMasterAccountException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException
                EventDataStoreNotFoundException; OrganizationsNotInUseException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_federation(x_amz_target, request_options=request_options))

    async def enable_federation(
        self, x_amz_target: XAmzTargetEnableFederationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Enables Lake query federation on the specified event
        data store. Federating an event data store lets you view the metadata associated with the event data store in
        the Glue Data Catalog and run SQL queries against your event data using Amazon Athena. The table metadata stored
        in the Glue Data Catalog lets the Athena query engine know how to find, read, and process the data that you want
        to query. When you enable Lake query federation, CloudTrail creates a managed database named aws:cloudtrail (if
        the database doesn't already exist) and a managed federated table in the Glue Data Catalog. The event data store
        ID is used for the table name. CloudTrail registers the role ARN and event data store in Lake Formation, the
        service responsible for allowing fine-grained access control of the federated resources in the Glue Data
        Catalog. For more information about Lake query federation, see Federate an event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; NoManagementAccountSLRExistsException CloudTrailAccessNotEnabledException;
                ConcurrentModificationException; EventDataStoreARNInvalidException;
                EventDataStoreFederationEnabledException; InactiveEventDataStoreException;
                InsufficientDependencyServiceAccessPermissionException; InvalidParameterException;
                NotOrganizationMasterAccountException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException
                EventDataStoreNotFoundException; OrganizationsNotInUseException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_federation(x_amz_target, request_options=request_options))

    async def get_event_configuration(
        self,
        x_amz_target: XAmzTargetGetEventConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the current event configuration settings for the specified event data store or trail. The response
        includes maximum event size configuration, the context key selectors configured for the event data store, and
        any aggregation settings configured for the trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; EventDataStoreARNInvalidException;
                InvalidEventDataStoreCategoryException; InvalidEventDataStoreStatusException;
                InvalidParameterCombinationException; InvalidParameterException; InvalidTrailNameException;
                OperationNotPermittedException; UnsupportedOperationException EventDataStoreNotFoundException;
                TrailNotFoundException NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_event_configuration(x_amz_target, request_options=request_options)
        )

    async def get_event_selectors(
        self,
        x_amz_target: XAmzTargetGetEventSelectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the settings for the event selectors that you configured for your trail. The information returned
        for your event selectors includes the following: If your event selector includes read-only events, write-only
        events, or all events. This applies to management events, data events, and network activity events. If your
        event selector includes management events. If your event selector includes network activity events, the event
        sources for which you are logging network activity events. If your event selector includes data events, the
        resources on which you are logging data events. For more information about logging management, data, and network
        activity events, see the following topics in the CloudTrail User Guide: Logging management events Logging data
        events Logging network activity events

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException NoManagementAccountSLRExistsException TrailNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_event_selectors(x_amz_target, request_options=request_options))

    async def get_insight_selectors(
        self,
        x_amz_target: XAmzTargetGetInsightSelectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the settings for the Insights event selectors that you configured for your trail or event data
        store. GetInsightSelectors shows if CloudTrail Insights logging is enabled and which Insights types are
        configured with corresponding event categories. If you run GetInsightSelectors on a trail or event data store
        that does not have Insights events enabled, the operation throws the exception InsightNotEnabledException
        Specify either the EventDataStore parameter to get Insights event selectors for an event data store, or the
        TrailName parameter to the get Insights event selectors for a trail. You cannot specify these parameters
        together. For more information, see Working with CloudTrail Insights in the CloudTrail User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InsightNotEnabledException; InvalidParameterCombinationException;
                InvalidParameterException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException NoManagementAccountSLRExistsException ThrottlingException
                TrailNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_insight_selectors(x_amz_target, request_options=request_options)
        )

    async def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Gets event data results of a query. You must specify
        the QueryID value returned by the StartQuery operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InsufficientEncryptionPolicyException; InvalidMaxResultsException; InvalidNextTokenException;
                InvalidParameterException; OperationNotPermittedException; UnsupportedOperationException
                EventDataStoreNotFoundException; QueryIdNotFoundException NoManagementAccountSLRExistsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_query_results(x_amz_target, request_options=request_options))

    async def get_trail_status(
        self, x_amz_target: XAmzTargetGetTrailStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a JSON-formatted list of information about the specified trail. Fields include information on
        delivery errors, Amazon SNS and Amazon S3 errors, and start and stop logging times for each trail. This
        operation returns trail status from a single Region. To return trail status from all Regions, you must call the
        operation on each Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException TrailNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_trail_status(x_amz_target, request_options=request_options))

    async def list_import_failures(
        self,
        x_amz_target: XAmzTargetListImportFailuresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns a list of failures for the specified import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_import_failures(x_amz_target, request_options=request_options))

    async def list_insights_data(
        self, x_amz_target: XAmzTargetListInsightsDataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns Insights events generated on a trail that logs data events. You can list Insights events that
        occurred in a Region within the last 90 days. ListInsightsData supports the following Dimensions for Insights
        events: Event ID Event name Event source All dimensions are optional. The default number of results returned is
        50, with a maximum of 50 possible. The response includes a token that you can use to get the next page of
        results. The rate of ListInsightsData requests is limited to two per second, per account, per Region. If this
        limit is exceeded, a throttling error occurs. For data event Insights on organization trails, only the
        management account and delegated administrator accounts can call ListInsightsData. For these callers, the API
        returns Insights events only for the caller's own account. Member accounts cannot call this API on organization
        trails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationNotPermittedException; UnsupportedOperationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.list_insights_data(x_amz_target, request_options=request_options))

    async def list_insights_metric_data(
        self,
        x_amz_target: XAmzTargetListInsightsMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Insights metrics data for trails that have enabled Insights. The request must include the
        EventSource, EventName, and InsightType parameters. If the InsightType is set to ApiErrorRateInsight, the
        request must also include the ErrorCode parameter. The following are the available time periods for
        ListInsightsMetricData. Each cutoff is inclusive. Data points with a period of 60 seconds (1-minute) are
        available for 15 days. Data points with a period of 300 seconds (5-minute) are available for 63 days. Data
        points with a period of 3600 seconds (1 hour) are available for 90 days. To use ListInsightsMetricData
        operation, you must have the following permissions: If ListInsightsMetricData is invoked with TrailName
        parameter, access to the ListInsightsMetricData API operation is linked to the cloudtrail:LookupEvents action
        and cloudtrail:ListInsightsData. To use this operation, you must have permissions to perform the
        cloudtrail:LookupEvents and cloudtrail:ListInsightsData action on the specific trail. If ListInsightsMetricData
        is invoked without TrailName parameter, access to the ListInsightsMetricData API operation is linked to the
        cloudtrail:LookupEvents action only. To use this o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; InvalidTrailNameException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_insights_metric_data(x_amz_target, request_options=request_options)
        )

    async def list_public_keys(
        self, x_amz_target: XAmzTargetListPublicKeysOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns all public keys whose private keys were used to sign the digest files within the specified time
        range. The public key is needed to validate digest files that were signed with its corresponding private key.
        CloudTrail uses different private and public key pairs per Region. Each digest file is signed with a private key
        unique to its Region. When you validate a digest file from a specific Region, you must look in the same Region
        for its corresponding public key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidTimeRangeException; InvalidTokenException; OperationNotPermittedException;
                UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_public_keys(x_amz_target, request_options=request_options))

    async def lookup_events2(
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
        return unwrap(await self._with_raw_response.lookup_events2(x_amz_target, request_options=request_options))

    async def put_audit_events(
        self,
        channel_arn: str,
        *,
        external_id: str | None = None,
        body: PutAuditEventsRequest | PutAuditEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutAuditEventsResponse:
        """Ingests your application events into CloudTrail Lake. A required parameter, auditEvents, accepts the JSON
        records (also called payload) of events that you want CloudTrail to ingest. You can add up to 100 of these
        events (or up to 1 MB) per PutAuditEvents request.

        Args:
            channel_arn: The ARN or ID (the ARN suffix) of a channel.
            external_id: A unique identifier that is conditionally required when the channel's resource policy includes
                an external ID. This value can be any string, such as a passphrase or account number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ChannelInsufficientPermission; ChannelNotFound; ChannelUnsupportedSchema; DuplicatedAuditEventId;
                InvalidChannelARN; UnsupportedOperationException ``error`` is ``ChannelInsufficientPermission |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_audit_events(
                channel_arn, external_id=external_id, body=body, request_options=request_options
            ),
        )

    async def put_event_configuration(
        self,
        x_amz_target: XAmzTargetPutEventConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the event configuration settings for the specified event data store or trail. This operation supports
        updating the maximum event size, adding or modifying context key selectors for event data store, and configuring
        aggregation settings for the trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; EventDataStoreARNInvalidException; InactiveEventDataStoreException;
                InsufficientDependencyServiceAccessPermissionException; InsufficientIAMAccessPermissionException;
                InvalidEventDataStoreCategoryException; InvalidEventDataStoreStatusException;
                InvalidHomeRegionException; InvalidParameterCombinationException; InvalidParameterException;
                InvalidTrailNameException; NotOrganizationMasterAccountException; OperationNotPermittedException;
                UnsupportedOperationException ConflictException EventDataStoreNotFoundException; TrailNotFoundException
                NoManagementAccountSLRExistsException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_event_configuration(x_amz_target, request_options=request_options)
        )

    async def put_event_selectors(
        self,
        x_amz_target: XAmzTargetPutEventSelectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures event selectors (also referred to as basic event selectors) or advanced event selectors for your
        trail. You can use either AdvancedEventSelectors or EventSelectors, but not both. If you apply
        AdvancedEventSelectors to a trail, any existing EventSelectors are overwritten. You can use
        AdvancedEventSelectors to log management events, data events for all resource types, and network activity
        events. You can use EventSelectors to log management events and data events for the following resource types:
        AWS::DynamoDB::Table AWS::Lambda::Function AWS::S3::Object You can't use EventSelectors to log network activity
        events. If you want your trail to log Insights events, be sure the event selector or advanced event selector
        enables logging of the Insights event types you want configured for your trail. For more information about
        logging Insights events, see Working with CloudTrail Insights in the CloudTrail User Guide. By default, trails
        created without specific event selectors are configured to log all read and write management events, and no data
        events or network activity events. When an event occurs in your account, CloudTrail evaluates the event
        selectors or advanced event selec

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InsufficientDependencyServiceAccessPermissionException;
                InvalidEventSelectorsException; InvalidHomeRegionException; InvalidTrailNameException;
                NotOrganizationMasterAccountException; OperationNotPermittedException; UnsupportedOperationException
                ConflictException NoManagementAccountSLRExistsException ThrottlingException TrailNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_event_selectors(x_amz_target, request_options=request_options))

    async def put_insight_selectors(
        self,
        x_amz_target: XAmzTargetPutInsightSelectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lets you enable Insights event logging on specific event categories by specifying the Insights selectors that
        you want to enable on an existing trail or event data store. You also use PutInsightSelectors to turn off
        Insights event logging, by passing an empty list of Insights types. The valid Insights event types are
        ApiErrorRateInsight and ApiCallRateInsight, and valid EventCategories are Management and Data. Insights on data
        events are not supported on event data stores. For event data stores, you can only enable Insights on management
        events. To enable Insights on an event data store, you must specify the ARNs (or ID suffix of the ARNs) for the
        source event data store (EventDataStore) and the destination event data store (InsightsDestination). The source
        event data store logs management events and enables Insights. The destination event data store logs Insights
        events based upon the management event activity of the source event data store. The source and destination event
        data stores must belong to the same Amazon Web Services account. To log Insights events for a trail, you must
        specify the name (TrailName) of the CloudTrail trail for which you want to change or add Insights se

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudTrailARNInvalidException; InsufficientEncryptionPolicyException; InvalidHomeRegionException;
                InvalidInsightSelectorsException; InvalidParameterCombinationException; InvalidParameterException;
                InvalidTrailNameException; KmsException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; UnsupportedOperationException ConflictException
                InsufficientS3BucketPolicyException; NoManagementAccountSLRExistsException
                S3BucketDoesNotExistException; TrailNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_insight_selectors(x_amz_target, request_options=request_options)
        )

    async def register_organization_delegated_admin(
        self,
        x_amz_target: XAmzTargetRegisterOrganizationDelegatedAdminOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers an organization’s member account as the CloudTrail delegated administrator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccountNotFoundException; OrganizationsNotInUseException AccountRegisteredException;
                CannotDelegateManagementAccountException; CloudTrailAccessNotEnabledException;
                DelegatedAdminAccountLimitExceededException; InsufficientDependencyServiceAccessPermissionException;
                InsufficientIAMAccessPermissionException; InvalidParameterException; OperationNotPermittedException;
                OrganizationNotInAllFeaturesModeException; UnsupportedOperationException ConflictException
                NotOrganizationManagementAccountException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_organization_delegated_admin(
                x_amz_target, request_options=request_options
            ),
        )

    async def search_sample_queries(
        self,
        x_amz_target: XAmzTargetSearchSampleQueriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Searches sample queries and returns a list of sample
        queries that are sorted by relevance. To search for sample queries, provide a natural language SearchPhrase in
        English.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationNotPermittedException; UnsupportedOperationException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.search_sample_queries(x_amz_target, request_options=request_options)
        )

    async def start_dashboard_refresh(
        self,
        x_amz_target: XAmzTargetStartDashboardRefreshOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts a refresh of the specified dashboard. Each
        time a dashboard is refreshed, CloudTrail runs queries to populate the dashboard's widgets. CloudTrail must be
        granted permissions to run the StartQuery operation on your behalf. To provide permissions, run the
        PutResourcePolicy operation to attach a resource-based policy to each event data store. For more information,
        see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventDataStoreNotFoundException InactiveEventDataStoreException; ResourceNotFoundException;
                ServiceQuotaExceededException; UnsupportedOperationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_dashboard_refresh(x_amz_target, request_options=request_options)
        )

    async def start_event_data_store_ingestion(
        self,
        x_amz_target: XAmzTargetStartEventDataStoreIngestionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts the ingestion of live events on an event data
        store specified as either an ARN or the ID portion of the ARN. To start ingestion, the event data store Status
        must be STOPPED_INGESTION and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreARNInvalidException;
                InsufficientDependencyServiceAccessPermissionException; InvalidEventDataStoreCategoryException;
                InvalidEventDataStoreStatusException; InvalidParameterException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; UnsupportedOperationException EventDataStoreNotFoundException
                NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_event_data_store_ingestion(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_logging(
        self, x_amz_target: XAmzTargetStartLoggingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts the recording of Amazon Web Services API calls and log file delivery for a trail. For a trail that is
        enabled in all Regions, this operation must be called from the Region in which the trail was created. This
        operation cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled
        in all Regions.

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
        return unwrap(await self._with_raw_response.start_logging(x_amz_target, request_options=request_options))

    async def stop_event_data_store_ingestion(
        self,
        x_amz_target: XAmzTargetStopEventDataStoreIngestionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Stops the ingestion of live events on an event data
        store specified as either an ARN or the ID portion of the ARN. To stop ingestion, the event data store Status
        must be ENABLED and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException EventDataStoreARNInvalidException;
                InsufficientDependencyServiceAccessPermissionException; InvalidEventDataStoreCategoryException;
                InvalidEventDataStoreStatusException; InvalidParameterException; NotOrganizationMasterAccountException;
                OperationNotPermittedException; UnsupportedOperationException EventDataStoreNotFoundException
                NoManagementAccountSLRExistsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_event_data_store_ingestion(x_amz_target, request_options=request_options)
        )

    async def stop_logging(
        self, x_amz_target: XAmzTargetStopLoggingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Suspends the recording of Amazon Web Services API calls and log file delivery for the specified trail. Under
        most circumstances, there is no need to use this action. You can update a trail without stopping it first. This
        action is the only way to stop recording. For a trail enabled in all Regions, this operation must be called from
        the Region in which the trail was created, or an InvalidHomeRegionException will occur. This operation cannot be
        called on the shadow trails (replicated trails in other Regions) of a trail enabled in all Regions.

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
        return unwrap(await self._with_raw_response.stop_logging(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_organization_delegated_admin(
        self,
        x_amz_target: XAmzTargetDeregisterOrganizationDelegatedAdminOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterOrganizationDelegatedAdminErrorBody]:
        """Removes CloudTrail delegated administrator permissions from a member account in an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterOrganizationDelegatedAdmin"),
            headers=[
                param[XAmzTargetDeregisterOrganizationDelegatedAdminOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_organization_delegated_admin_error_mapper,
            request_options=request_options,
        )

    def disable_federation(
        self, x_amz_target: XAmzTargetDisableFederationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableFederationErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Disables Lake query federation on the specified event
        data store. When you disable federation, CloudTrail disables the integration with Glue, Lake Formation, and
        Amazon Athena. After disabling Lake query federation, you can no longer query your event data in Amazon Athena.
        No CloudTrail Lake data is deleted when you disable federation and you can continue to run queries in CloudTrail
        Lake.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableFederation"),
            headers=[
                param[XAmzTargetDisableFederationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_federation_error_mapper,
            request_options=request_options,
        )

    def enable_federation(
        self, x_amz_target: XAmzTargetEnableFederationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableFederationErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Enables Lake query federation on the specified event
        data store. Federating an event data store lets you view the metadata associated with the event data store in
        the Glue Data Catalog and run SQL queries against your event data using Amazon Athena. The table metadata stored
        in the Glue Data Catalog lets the Athena query engine know how to find, read, and process the data that you want
        to query. When you enable Lake query federation, CloudTrail creates a managed database named aws:cloudtrail (if
        the database doesn't already exist) and a managed federated table in the Glue Data Catalog. The event data store
        ID is used for the table name. CloudTrail registers the role ARN and event data store in Lake Formation, the
        service responsible for allowing fine-grained access control of the federated resources in the Glue Data
        Catalog. For more information about Lake query federation, see Federate an event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableFederation"),
            headers=[
                param[XAmzTargetEnableFederationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_federation_error_mapper,
            request_options=request_options,
        )

    def get_event_configuration(
        self, x_amz_target: XAmzTargetGetEventConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEventConfigurationErrorBody]:
        """Retrieves the current event configuration settings for the specified event data store or trail. The response
        includes maximum event size configuration, the context key selectors configured for the event data store, and
        any aggregation settings configured for the trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventConfiguration"),
            headers=[
                param[XAmzTargetGetEventConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_event_configuration_error_mapper,
            request_options=request_options,
        )

    def get_event_selectors(
        self, x_amz_target: XAmzTargetGetEventSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEventSelectorsErrorBody]:
        """Describes the settings for the event selectors that you configured for your trail. The information returned
        for your event selectors includes the following: If your event selector includes read-only events, write-only
        events, or all events. This applies to management events, data events, and network activity events. If your
        event selector includes management events. If your event selector includes network activity events, the event
        sources for which you are logging network activity events. If your event selector includes data events, the
        resources on which you are logging data events. For more information about logging management, data, and network
        activity events, see the following topics in the CloudTrail User Guide: Logging management events Logging data
        events Logging network activity events

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventSelectors"),
            headers=[
                param[XAmzTargetGetEventSelectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_event_selectors_error_mapper,
            request_options=request_options,
        )

    def get_insight_selectors(
        self, x_amz_target: XAmzTargetGetInsightSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInsightSelectorsErrorBody]:
        """Describes the settings for the Insights event selectors that you configured for your trail or event data
        store. GetInsightSelectors shows if CloudTrail Insights logging is enabled and which Insights types are
        configured with corresponding event categories. If you run GetInsightSelectors on a trail or event data store
        that does not have Insights events enabled, the operation throws the exception InsightNotEnabledException
        Specify either the EventDataStore parameter to get Insights event selectors for an event data store, or the
        TrailName parameter to the get Insights event selectors for a trail. You cannot specify these parameters
        together. For more information, see Working with CloudTrail Insights in the CloudTrail User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInsightSelectors"),
            headers=[
                param[XAmzTargetGetInsightSelectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_insight_selectors_error_mapper,
            request_options=request_options,
        )

    def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetQueryResultsErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Gets event data results of a query. You must specify
        the QueryID value returned by the StartQuery operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryResults"),
            headers=[
                param[XAmzTargetGetQueryResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_query_results_error_mapper,
            request_options=request_options,
        )

    def get_trail_status(
        self, x_amz_target: XAmzTargetGetTrailStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTrailStatusErrorBody]:
        """Returns a JSON-formatted list of information about the specified trail. Fields include information on
        delivery errors, Amazon SNS and Amazon S3 errors, and start and stop logging times for each trail. This
        operation returns trail status from a single Region. To return trail status from all Regions, you must call the
        operation on each Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTrailStatus"),
            headers=[
                param[XAmzTargetGetTrailStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_trail_status_error_mapper,
            request_options=request_options,
        )

    def list_import_failures(
        self, x_amz_target: XAmzTargetListImportFailuresOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListImportFailuresErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns a list of failures for the specified import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImportFailures"),
            headers=[
                param[XAmzTargetListImportFailuresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_import_failures_error_mapper,
            request_options=request_options,
        )

    def list_insights_data(
        self, x_amz_target: XAmzTargetListInsightsDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInsightsDataErrorBody]:
        """Returns Insights events generated on a trail that logs data events. You can list Insights events that
        occurred in a Region within the last 90 days. ListInsightsData supports the following Dimensions for Insights
        events: Event ID Event name Event source All dimensions are optional. The default number of results returned is
        50, with a maximum of 50 possible. The response includes a token that you can use to get the next page of
        results. The rate of ListInsightsData requests is limited to two per second, per account, per Region. If this
        limit is exceeded, a throttling error occurs. For data event Insights on organization trails, only the
        management account and delegated administrator accounts can call ListInsightsData. For these callers, the API
        returns Insights events only for the caller's own account. Member accounts cannot call this API on organization
        trails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInsightsData"),
            headers=[
                param[XAmzTargetListInsightsDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_insights_data_error_mapper,
            request_options=request_options,
        )

    def list_insights_metric_data(
        self,
        x_amz_target: XAmzTargetListInsightsMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInsightsMetricDataErrorBody]:
        """Returns Insights metrics data for trails that have enabled Insights. The request must include the
        EventSource, EventName, and InsightType parameters. If the InsightType is set to ApiErrorRateInsight, the
        request must also include the ErrorCode parameter. The following are the available time periods for
        ListInsightsMetricData. Each cutoff is inclusive. Data points with a period of 60 seconds (1-minute) are
        available for 15 days. Data points with a period of 300 seconds (5-minute) are available for 63 days. Data
        points with a period of 3600 seconds (1 hour) are available for 90 days. To use ListInsightsMetricData
        operation, you must have the following permissions: If ListInsightsMetricData is invoked with TrailName
        parameter, access to the ListInsightsMetricData API operation is linked to the cloudtrail:LookupEvents action
        and cloudtrail:ListInsightsData. To use this operation, you must have permissions to perform the
        cloudtrail:LookupEvents and cloudtrail:ListInsightsData action on the specific trail. If ListInsightsMetricData
        is invoked without TrailName parameter, access to the ListInsightsMetricData API operation is linked to the
        cloudtrail:LookupEvents action only. To use this o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInsightsMetricData"),
            headers=[
                param[XAmzTargetListInsightsMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_insights_metric_data_error_mapper,
            request_options=request_options,
        )

    def list_public_keys(
        self, x_amz_target: XAmzTargetListPublicKeysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPublicKeysErrorBody]:
        """Returns all public keys whose private keys were used to sign the digest files within the specified time
        range. The public key is needed to validate digest files that were signed with its corresponding private key.
        CloudTrail uses different private and public key pairs per Region. Each digest file is signed with a private key
        unique to its Region. When you validate a digest file from a specific Region, you must look in the same Region
        for its corresponding public key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPublicKeys"),
            headers=[
                param[XAmzTargetListPublicKeysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_public_keys_error_mapper,
            request_options=request_options,
        )

    def lookup_events2(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, LookupEvents2ErrorBody]:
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
            error_mapper=lookup_events2_error_mapper,
            request_options=request_options,
        )

    def put_audit_events(
        self,
        channel_arn: str,
        *,
        external_id: str | None = None,
        body: PutAuditEventsRequest | PutAuditEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAuditEventsResponse, PutAuditEventsErrorBody]:
        """Ingests your application events into CloudTrail Lake. A required parameter, auditEvents, accepts the JSON
        records (also called payload) of events that you want CloudTrail to ingest. You can add up to 100 of these
        events (or up to 1 MB) per PutAuditEvents request.

        Args:
            channel_arn: The ARN or ID (the ARN suffix) of a channel.
            external_id: A unique identifier that is conditionally required when the channel's resource policy includes
                an external ID. This value can be any string, such as a passphrase or account number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/PutAuditEvents"),
            query_params=[param[str]("channelArn", channel_arn), param[str | None]("externalId", external_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutAuditEventsRequest | PutAuditEventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutAuditEventsResponse],
            error_mapper=put_audit_events_error_mapper,
            request_options=request_options,
        )

    def put_event_configuration(
        self, x_amz_target: XAmzTargetPutEventConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutEventConfigurationErrorBody]:
        """Updates the event configuration settings for the specified event data store or trail. This operation supports
        updating the maximum event size, adding or modifying context key selectors for event data store, and configuring
        aggregation settings for the trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEventConfiguration"),
            headers=[
                param[XAmzTargetPutEventConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_event_configuration_error_mapper,
            request_options=request_options,
        )

    def put_event_selectors(
        self, x_amz_target: XAmzTargetPutEventSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutEventSelectorsErrorBody]:
        """Configures event selectors (also referred to as basic event selectors) or advanced event selectors for your
        trail. You can use either AdvancedEventSelectors or EventSelectors, but not both. If you apply
        AdvancedEventSelectors to a trail, any existing EventSelectors are overwritten. You can use
        AdvancedEventSelectors to log management events, data events for all resource types, and network activity
        events. You can use EventSelectors to log management events and data events for the following resource types:
        AWS::DynamoDB::Table AWS::Lambda::Function AWS::S3::Object You can't use EventSelectors to log network activity
        events. If you want your trail to log Insights events, be sure the event selector or advanced event selector
        enables logging of the Insights event types you want configured for your trail. For more information about
        logging Insights events, see Working with CloudTrail Insights in the CloudTrail User Guide. By default, trails
        created without specific event selectors are configured to log all read and write management events, and no data
        events or network activity events. When an event occurs in your account, CloudTrail evaluates the event
        selectors or advanced event selec

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEventSelectors"),
            headers=[
                param[XAmzTargetPutEventSelectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_event_selectors_error_mapper,
            request_options=request_options,
        )

    def put_insight_selectors(
        self, x_amz_target: XAmzTargetPutInsightSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutInsightSelectorsErrorBody]:
        """Lets you enable Insights event logging on specific event categories by specifying the Insights selectors that
        you want to enable on an existing trail or event data store. You also use PutInsightSelectors to turn off
        Insights event logging, by passing an empty list of Insights types. The valid Insights event types are
        ApiErrorRateInsight and ApiCallRateInsight, and valid EventCategories are Management and Data. Insights on data
        events are not supported on event data stores. For event data stores, you can only enable Insights on management
        events. To enable Insights on an event data store, you must specify the ARNs (or ID suffix of the ARNs) for the
        source event data store (EventDataStore) and the destination event data store (InsightsDestination). The source
        event data store logs management events and enables Insights. The destination event data store logs Insights
        events based upon the management event activity of the source event data store. The source and destination event
        data stores must belong to the same Amazon Web Services account. To log Insights events for a trail, you must
        specify the name (TrailName) of the CloudTrail trail for which you want to change or add Insights se

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutInsightSelectors"),
            headers=[
                param[XAmzTargetPutInsightSelectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_insight_selectors_error_mapper,
            request_options=request_options,
        )

    def register_organization_delegated_admin(
        self,
        x_amz_target: XAmzTargetRegisterOrganizationDelegatedAdminOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterOrganizationDelegatedAdminErrorBody]:
        """Registers an organization’s member account as the CloudTrail delegated administrator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterOrganizationDelegatedAdmin"),
            headers=[
                param[XAmzTargetRegisterOrganizationDelegatedAdminOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_organization_delegated_admin_error_mapper,
            request_options=request_options,
        )

    def search_sample_queries(
        self, x_amz_target: XAmzTargetSearchSampleQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SearchSampleQueriesErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Searches sample queries and returns a list of sample
        queries that are sorted by relevance. To search for sample queries, provide a natural language SearchPhrase in
        English.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SearchSampleQueries"),
            headers=[
                param[XAmzTargetSearchSampleQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=search_sample_queries_error_mapper,
            request_options=request_options,
        )

    def start_dashboard_refresh(
        self, x_amz_target: XAmzTargetStartDashboardRefreshOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartDashboardRefreshErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts a refresh of the specified dashboard. Each
        time a dashboard is refreshed, CloudTrail runs queries to populate the dashboard's widgets. CloudTrail must be
        granted permissions to run the StartQuery operation on your behalf. To provide permissions, run the
        PutResourcePolicy operation to attach a resource-based policy to each event data store. For more information,
        see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartDashboardRefresh"),
            headers=[
                param[XAmzTargetStartDashboardRefreshOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_dashboard_refresh_error_mapper,
            request_options=request_options,
        )

    def start_event_data_store_ingestion(
        self,
        x_amz_target: XAmzTargetStartEventDataStoreIngestionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartEventDataStoreIngestionErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts the ingestion of live events on an event data
        store specified as either an ARN or the ID portion of the ARN. To start ingestion, the event data store Status
        must be STOPPED_INGESTION and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartEventDataStoreIngestion"),
            headers=[
                param[XAmzTargetStartEventDataStoreIngestionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_event_data_store_ingestion_error_mapper,
            request_options=request_options,
        )

    def start_logging(
        self, x_amz_target: XAmzTargetStartLoggingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartLoggingErrorBody]:
        """Starts the recording of Amazon Web Services API calls and log file delivery for a trail. For a trail that is
        enabled in all Regions, this operation must be called from the Region in which the trail was created. This
        operation cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled
        in all Regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartLogging"),
            headers=[
                param[XAmzTargetStartLoggingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_logging_error_mapper,
            request_options=request_options,
        )

    def stop_event_data_store_ingestion(
        self,
        x_amz_target: XAmzTargetStopEventDataStoreIngestionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopEventDataStoreIngestionErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Stops the ingestion of live events on an event data
        store specified as either an ARN or the ID portion of the ARN. To stop ingestion, the event data store Status
        must be ENABLED and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopEventDataStoreIngestion"),
            headers=[
                param[XAmzTargetStopEventDataStoreIngestionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_event_data_store_ingestion_error_mapper,
            request_options=request_options,
        )

    def stop_logging(
        self, x_amz_target: XAmzTargetStopLoggingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopLoggingErrorBody]:
        """Suspends the recording of Amazon Web Services API calls and log file delivery for the specified trail. Under
        most circumstances, there is no need to use this action. You can update a trail without stopping it first. This
        action is the only way to stop recording. For a trail enabled in all Regions, this operation must be called from
        the Region in which the trail was created, or an InvalidHomeRegionException will occur. This operation cannot be
        called on the shadow trails (replicated trails in other Regions) of a trail enabled in all Regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopLogging"),
            headers=[
                param[XAmzTargetStopLoggingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_logging_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_organization_delegated_admin(
        self,
        x_amz_target: XAmzTargetDeregisterOrganizationDelegatedAdminOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterOrganizationDelegatedAdminErrorBody]:
        """Removes CloudTrail delegated administrator permissions from a member account in an organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterOrganizationDelegatedAdmin"),
            headers=[
                param[XAmzTargetDeregisterOrganizationDelegatedAdminOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_organization_delegated_admin_error_mapper,
            request_options=request_options,
        )

    async def disable_federation(
        self,
        x_amz_target: XAmzTargetDisableFederationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableFederationErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Disables Lake query federation on the specified event
        data store. When you disable federation, CloudTrail disables the integration with Glue, Lake Formation, and
        Amazon Athena. After disabling Lake query federation, you can no longer query your event data in Amazon Athena.
        No CloudTrail Lake data is deleted when you disable federation and you can continue to run queries in CloudTrail
        Lake.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableFederation"),
            headers=[
                param[XAmzTargetDisableFederationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_federation_error_mapper,
            request_options=request_options,
        )

    async def enable_federation(
        self, x_amz_target: XAmzTargetEnableFederationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableFederationErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Enables Lake query federation on the specified event
        data store. Federating an event data store lets you view the metadata associated with the event data store in
        the Glue Data Catalog and run SQL queries against your event data using Amazon Athena. The table metadata stored
        in the Glue Data Catalog lets the Athena query engine know how to find, read, and process the data that you want
        to query. When you enable Lake query federation, CloudTrail creates a managed database named aws:cloudtrail (if
        the database doesn't already exist) and a managed federated table in the Glue Data Catalog. The event data store
        ID is used for the table name. CloudTrail registers the role ARN and event data store in Lake Formation, the
        service responsible for allowing fine-grained access control of the federated resources in the Glue Data
        Catalog. For more information about Lake query federation, see Federate an event data store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableFederation"),
            headers=[
                param[XAmzTargetEnableFederationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_federation_error_mapper,
            request_options=request_options,
        )

    async def get_event_configuration(
        self,
        x_amz_target: XAmzTargetGetEventConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEventConfigurationErrorBody]:
        """Retrieves the current event configuration settings for the specified event data store or trail. The response
        includes maximum event size configuration, the context key selectors configured for the event data store, and
        any aggregation settings configured for the trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventConfiguration"),
            headers=[
                param[XAmzTargetGetEventConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_event_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_event_selectors(
        self,
        x_amz_target: XAmzTargetGetEventSelectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEventSelectorsErrorBody]:
        """Describes the settings for the event selectors that you configured for your trail. The information returned
        for your event selectors includes the following: If your event selector includes read-only events, write-only
        events, or all events. This applies to management events, data events, and network activity events. If your
        event selector includes management events. If your event selector includes network activity events, the event
        sources for which you are logging network activity events. If your event selector includes data events, the
        resources on which you are logging data events. For more information about logging management, data, and network
        activity events, see the following topics in the CloudTrail User Guide: Logging management events Logging data
        events Logging network activity events

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventSelectors"),
            headers=[
                param[XAmzTargetGetEventSelectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_event_selectors_error_mapper,
            request_options=request_options,
        )

    async def get_insight_selectors(
        self,
        x_amz_target: XAmzTargetGetInsightSelectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInsightSelectorsErrorBody]:
        """Describes the settings for the Insights event selectors that you configured for your trail or event data
        store. GetInsightSelectors shows if CloudTrail Insights logging is enabled and which Insights types are
        configured with corresponding event categories. If you run GetInsightSelectors on a trail or event data store
        that does not have Insights events enabled, the operation throws the exception InsightNotEnabledException
        Specify either the EventDataStore parameter to get Insights event selectors for an event data store, or the
        TrailName parameter to the get Insights event selectors for a trail. You cannot specify these parameters
        together. For more information, see Working with CloudTrail Insights in the CloudTrail User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInsightSelectors"),
            headers=[
                param[XAmzTargetGetInsightSelectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_insight_selectors_error_mapper,
            request_options=request_options,
        )

    async def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetQueryResultsErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Gets event data results of a query. You must specify
        the QueryID value returned by the StartQuery operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryResults"),
            headers=[
                param[XAmzTargetGetQueryResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_query_results_error_mapper,
            request_options=request_options,
        )

    async def get_trail_status(
        self, x_amz_target: XAmzTargetGetTrailStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTrailStatusErrorBody]:
        """Returns a JSON-formatted list of information about the specified trail. Fields include information on
        delivery errors, Amazon SNS and Amazon S3 errors, and start and stop logging times for each trail. This
        operation returns trail status from a single Region. To return trail status from all Regions, you must call the
        operation on each Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTrailStatus"),
            headers=[
                param[XAmzTargetGetTrailStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_trail_status_error_mapper,
            request_options=request_options,
        )

    async def list_import_failures(
        self,
        x_amz_target: XAmzTargetListImportFailuresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListImportFailuresErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Returns a list of failures for the specified import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImportFailures"),
            headers=[
                param[XAmzTargetListImportFailuresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_import_failures_error_mapper,
            request_options=request_options,
        )

    async def list_insights_data(
        self, x_amz_target: XAmzTargetListInsightsDataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInsightsDataErrorBody]:
        """Returns Insights events generated on a trail that logs data events. You can list Insights events that
        occurred in a Region within the last 90 days. ListInsightsData supports the following Dimensions for Insights
        events: Event ID Event name Event source All dimensions are optional. The default number of results returned is
        50, with a maximum of 50 possible. The response includes a token that you can use to get the next page of
        results. The rate of ListInsightsData requests is limited to two per second, per account, per Region. If this
        limit is exceeded, a throttling error occurs. For data event Insights on organization trails, only the
        management account and delegated administrator accounts can call ListInsightsData. For these callers, the API
        returns Insights events only for the caller's own account. Member accounts cannot call this API on organization
        trails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInsightsData"),
            headers=[
                param[XAmzTargetListInsightsDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_insights_data_error_mapper,
            request_options=request_options,
        )

    async def list_insights_metric_data(
        self,
        x_amz_target: XAmzTargetListInsightsMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInsightsMetricDataErrorBody]:
        """Returns Insights metrics data for trails that have enabled Insights. The request must include the
        EventSource, EventName, and InsightType parameters. If the InsightType is set to ApiErrorRateInsight, the
        request must also include the ErrorCode parameter. The following are the available time periods for
        ListInsightsMetricData. Each cutoff is inclusive. Data points with a period of 60 seconds (1-minute) are
        available for 15 days. Data points with a period of 300 seconds (5-minute) are available for 63 days. Data
        points with a period of 3600 seconds (1 hour) are available for 90 days. To use ListInsightsMetricData
        operation, you must have the following permissions: If ListInsightsMetricData is invoked with TrailName
        parameter, access to the ListInsightsMetricData API operation is linked to the cloudtrail:LookupEvents action
        and cloudtrail:ListInsightsData. To use this operation, you must have permissions to perform the
        cloudtrail:LookupEvents and cloudtrail:ListInsightsData action on the specific trail. If ListInsightsMetricData
        is invoked without TrailName parameter, access to the ListInsightsMetricData API operation is linked to the
        cloudtrail:LookupEvents action only. To use this o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInsightsMetricData"),
            headers=[
                param[XAmzTargetListInsightsMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_insights_metric_data_error_mapper,
            request_options=request_options,
        )

    async def list_public_keys(
        self, x_amz_target: XAmzTargetListPublicKeysOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPublicKeysErrorBody]:
        """Returns all public keys whose private keys were used to sign the digest files within the specified time
        range. The public key is needed to validate digest files that were signed with its corresponding private key.
        CloudTrail uses different private and public key pairs per Region. Each digest file is signed with a private key
        unique to its Region. When you validate a digest file from a specific Region, you must look in the same Region
        for its corresponding public key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPublicKeys"),
            headers=[
                param[XAmzTargetListPublicKeysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_public_keys_error_mapper,
            request_options=request_options,
        )

    async def lookup_events2(
        self,
        x_amz_target: XAmzTargetAwsCloudTrailEventsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, LookupEvents2ErrorBody]:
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
            error_mapper=lookup_events2_error_mapper,
            request_options=request_options,
        )

    async def put_audit_events(
        self,
        channel_arn: str,
        *,
        external_id: str | None = None,
        body: PutAuditEventsRequest | PutAuditEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAuditEventsResponse, PutAuditEventsErrorBody]:
        """Ingests your application events into CloudTrail Lake. A required parameter, auditEvents, accepts the JSON
        records (also called payload) of events that you want CloudTrail to ingest. You can add up to 100 of these
        events (or up to 1 MB) per PutAuditEvents request.

        Args:
            channel_arn: The ARN or ID (the ARN suffix) of a channel.
            external_id: A unique identifier that is conditionally required when the channel's resource policy includes
                an external ID. This value can be any string, such as a passphrase or account number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/PutAuditEvents"),
            query_params=[param[str]("channelArn", channel_arn), param[str | None]("externalId", external_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutAuditEventsRequest | PutAuditEventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutAuditEventsResponse],
            error_mapper=put_audit_events_error_mapper,
            request_options=request_options,
        )

    async def put_event_configuration(
        self,
        x_amz_target: XAmzTargetPutEventConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutEventConfigurationErrorBody]:
        """Updates the event configuration settings for the specified event data store or trail. This operation supports
        updating the maximum event size, adding or modifying context key selectors for event data store, and configuring
        aggregation settings for the trail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEventConfiguration"),
            headers=[
                param[XAmzTargetPutEventConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_event_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_event_selectors(
        self,
        x_amz_target: XAmzTargetPutEventSelectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutEventSelectorsErrorBody]:
        """Configures event selectors (also referred to as basic event selectors) or advanced event selectors for your
        trail. You can use either AdvancedEventSelectors or EventSelectors, but not both. If you apply
        AdvancedEventSelectors to a trail, any existing EventSelectors are overwritten. You can use
        AdvancedEventSelectors to log management events, data events for all resource types, and network activity
        events. You can use EventSelectors to log management events and data events for the following resource types:
        AWS::DynamoDB::Table AWS::Lambda::Function AWS::S3::Object You can't use EventSelectors to log network activity
        events. If you want your trail to log Insights events, be sure the event selector or advanced event selector
        enables logging of the Insights event types you want configured for your trail. For more information about
        logging Insights events, see Working with CloudTrail Insights in the CloudTrail User Guide. By default, trails
        created without specific event selectors are configured to log all read and write management events, and no data
        events or network activity events. When an event occurs in your account, CloudTrail evaluates the event
        selectors or advanced event selec

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEventSelectors"),
            headers=[
                param[XAmzTargetPutEventSelectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_event_selectors_error_mapper,
            request_options=request_options,
        )

    async def put_insight_selectors(
        self,
        x_amz_target: XAmzTargetPutInsightSelectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutInsightSelectorsErrorBody]:
        """Lets you enable Insights event logging on specific event categories by specifying the Insights selectors that
        you want to enable on an existing trail or event data store. You also use PutInsightSelectors to turn off
        Insights event logging, by passing an empty list of Insights types. The valid Insights event types are
        ApiErrorRateInsight and ApiCallRateInsight, and valid EventCategories are Management and Data. Insights on data
        events are not supported on event data stores. For event data stores, you can only enable Insights on management
        events. To enable Insights on an event data store, you must specify the ARNs (or ID suffix of the ARNs) for the
        source event data store (EventDataStore) and the destination event data store (InsightsDestination). The source
        event data store logs management events and enables Insights. The destination event data store logs Insights
        events based upon the management event activity of the source event data store. The source and destination event
        data stores must belong to the same Amazon Web Services account. To log Insights events for a trail, you must
        specify the name (TrailName) of the CloudTrail trail for which you want to change or add Insights se

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutInsightSelectors"),
            headers=[
                param[XAmzTargetPutInsightSelectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_insight_selectors_error_mapper,
            request_options=request_options,
        )

    async def register_organization_delegated_admin(
        self,
        x_amz_target: XAmzTargetRegisterOrganizationDelegatedAdminOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterOrganizationDelegatedAdminErrorBody]:
        """Registers an organization’s member account as the CloudTrail delegated administrator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterOrganizationDelegatedAdmin"),
            headers=[
                param[XAmzTargetRegisterOrganizationDelegatedAdminOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_organization_delegated_admin_error_mapper,
            request_options=request_options,
        )

    async def search_sample_queries(
        self,
        x_amz_target: XAmzTargetSearchSampleQueriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SearchSampleQueriesErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Searches sample queries and returns a list of sample
        queries that are sorted by relevance. To search for sample queries, provide a natural language SearchPhrase in
        English.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SearchSampleQueries"),
            headers=[
                param[XAmzTargetSearchSampleQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=search_sample_queries_error_mapper,
            request_options=request_options,
        )

    async def start_dashboard_refresh(
        self,
        x_amz_target: XAmzTargetStartDashboardRefreshOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDashboardRefreshErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts a refresh of the specified dashboard. Each
        time a dashboard is refreshed, CloudTrail runs queries to populate the dashboard's widgets. CloudTrail must be
        granted permissions to run the StartQuery operation on your behalf. To provide permissions, run the
        PutResourcePolicy operation to attach a resource-based policy to each event data store. For more information,
        see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartDashboardRefresh"),
            headers=[
                param[XAmzTargetStartDashboardRefreshOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_dashboard_refresh_error_mapper,
            request_options=request_options,
        )

    async def start_event_data_store_ingestion(
        self,
        x_amz_target: XAmzTargetStartEventDataStoreIngestionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartEventDataStoreIngestionErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Starts the ingestion of live events on an event data
        store specified as either an ARN or the ID portion of the ARN. To start ingestion, the event data store Status
        must be STOPPED_INGESTION and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartEventDataStoreIngestion"),
            headers=[
                param[XAmzTargetStartEventDataStoreIngestionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_event_data_store_ingestion_error_mapper,
            request_options=request_options,
        )

    async def start_logging(
        self, x_amz_target: XAmzTargetStartLoggingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartLoggingErrorBody]:
        """Starts the recording of Amazon Web Services API calls and log file delivery for a trail. For a trail that is
        enabled in all Regions, this operation must be called from the Region in which the trail was created. This
        operation cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled
        in all Regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartLogging"),
            headers=[
                param[XAmzTargetStartLoggingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_logging_error_mapper,
            request_options=request_options,
        )

    async def stop_event_data_store_ingestion(
        self,
        x_amz_target: XAmzTargetStopEventDataStoreIngestionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopEventDataStoreIngestionErrorBody]:
        """CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use
        CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For
        more information, see CloudTrail Lake availability change. Stops the ingestion of live events on an event data
        store specified as either an ARN or the ID portion of the ARN. To stop ingestion, the event data store Status
        must be ENABLED and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopEventDataStoreIngestion"),
            headers=[
                param[XAmzTargetStopEventDataStoreIngestionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_event_data_store_ingestion_error_mapper,
            request_options=request_options,
        )

    async def stop_logging(
        self, x_amz_target: XAmzTargetStopLoggingOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopLoggingErrorBody]:
        """Suspends the recording of Amazon Web Services API calls and log file delivery for the specified trail. Under
        most circumstances, there is no need to use this action. You can update a trail without stopping it first. This
        action is the only way to stop recording. For a trail enabled in all Regions, this operation must be called from
        the Region in which the trail was created, or an InvalidHomeRegionException will occur. This operation cannot be
        called on the shadow trails (replicated trails in other Regions) of a trail enabled in all Regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopLogging"),
            headers=[
                param[XAmzTargetStopLoggingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_logging_error_mapper,
            request_options=request_options,
        )
