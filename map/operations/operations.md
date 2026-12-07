<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_cloudtrail/apis/operations.py` · 24 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.deregister_organization_delegated_admin

- **Route**: `POST /#DeregisterOrganizationDelegatedAdmin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_organization_delegated_admin(x_amz_target: XAmzTargetDeregisterOrganizationDelegatedAdminOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterOrganizationDelegatedAdminErrorBody]`
- **Error**: `DeregisterOrganizationDelegatedAdminErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeregisterOrganizationDelegatedAdminOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_deregister_organization_delegated_admin.py` |
| `DeregisterOrganizationDelegatedAdminErrorBody` | `amazon_cloudtrail/errors/deregister_organization_delegated_admin_error.py` |

### client.operations.disable_federation

- **Route**: `POST /#DisableFederation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_federation(x_amz_target: XAmzTargetDisableFederationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableFederationErrorBody]`
- **Error**: `DisableFederationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableFederationOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_disable_federation.py` |
| `DisableFederationErrorBody` | `amazon_cloudtrail/errors/disable_federation_error.py` |

### client.operations.enable_federation

- **Route**: `POST /#EnableFederation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_federation(x_amz_target: XAmzTargetEnableFederationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableFederationErrorBody]`
- **Error**: `EnableFederationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableFederationOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_enable_federation.py` |
| `EnableFederationErrorBody` | `amazon_cloudtrail/errors/enable_federation_error.py` |

### client.operations.get_event_configuration

- **Route**: `POST /#GetEventConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_event_configuration(x_amz_target: XAmzTargetGetEventConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEventConfigurationErrorBody]`
- **Error**: `GetEventConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEventConfigurationOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_get_event_configuration.py` |
| `GetEventConfigurationErrorBody` | `amazon_cloudtrail/errors/get_event_configuration_error.py` |

### client.operations.get_event_selectors

- **Route**: `POST /#GetEventSelectors`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_event_selectors(x_amz_target: XAmzTargetGetEventSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEventSelectorsErrorBody]`
- **Error**: `GetEventSelectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEventSelectorsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_get_event_selectors.py` |
| `GetEventSelectorsErrorBody` | `amazon_cloudtrail/errors/get_event_selectors_error.py` |

### client.operations.get_insight_selectors

- **Route**: `POST /#GetInsightSelectors`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_insight_selectors(x_amz_target: XAmzTargetGetInsightSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInsightSelectorsErrorBody]`
- **Error**: `GetInsightSelectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInsightSelectorsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_get_insight_selectors.py` |
| `GetInsightSelectorsErrorBody` | `amazon_cloudtrail/errors/get_insight_selectors_error.py` |

### client.operations.get_query_results

- **Route**: `POST /#GetQueryResults`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_query_results(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetQueryResultsErrorBody]`
- **Error**: `GetQueryResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetQueryResultsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_get_query_results.py` |
| `GetQueryResultsErrorBody` | `amazon_cloudtrail/errors/get_query_results_error.py` |

### client.operations.get_trail_status

- **Route**: `POST /#GetTrailStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_trail_status(x_amz_target: XAmzTargetGetTrailStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTrailStatusErrorBody]`
- **Error**: `GetTrailStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTrailStatusOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_get_trail_status.py` |
| `GetTrailStatusErrorBody` | `amazon_cloudtrail/errors/get_trail_status_error.py` |

### client.operations.list_import_failures

- **Route**: `POST /#ListImportFailures`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_import_failures(x_amz_target: XAmzTargetListImportFailuresOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListImportFailuresErrorBody]`
- **Error**: `ListImportFailuresErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListImportFailuresOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_import_failures.py` |
| `ListImportFailuresErrorBody` | `amazon_cloudtrail/errors/list_import_failures_error.py` |

### client.operations.list_insights_data

- **Route**: `POST /#ListInsightsData`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_insights_data(x_amz_target: XAmzTargetListInsightsDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInsightsDataErrorBody]`
- **Error**: `ListInsightsDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInsightsDataOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_insights_data.py` |
| `ListInsightsDataErrorBody` | `amazon_cloudtrail/errors/list_insights_data_error.py` |

### client.operations.list_insights_metric_data

- **Route**: `POST /#ListInsightsMetricData`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_insights_metric_data(x_amz_target: XAmzTargetListInsightsMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInsightsMetricDataErrorBody]`
- **Error**: `ListInsightsMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInsightsMetricDataOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_insights_metric_data.py` |
| `ListInsightsMetricDataErrorBody` | `amazon_cloudtrail/errors/list_insights_metric_data_error.py` |

### client.operations.list_public_keys

- **Route**: `POST /#ListPublicKeys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_public_keys(x_amz_target: XAmzTargetListPublicKeysOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPublicKeysErrorBody]`
- **Error**: `ListPublicKeysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPublicKeysOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_public_keys.py` |
| `ListPublicKeysErrorBody` | `amazon_cloudtrail/errors/list_public_keys_error.py` |

### client.operations.lookup_events2

- **Route**: `POST /#LookupEvents`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def lookup_events2(x_amz_target: XAmzTargetAwsCloudTrailEventsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, LookupEvents2ErrorBody]`
- **Error**: `LookupEvents2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudTrailEventsApiOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_events_api.py` |
| `LookupEvents2ErrorBody` | `amazon_cloudtrail/errors/lookup_events2_error.py` |

### client.operations.put_audit_events

- **Route**: `POST /PutAuditEvents`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_audit_events(channel_arn: str, *, external_id: str | None = None, body: PutAuditEventsRequest | PutAuditEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `channel_arn`
- **Params**: `channel_arn` — query `channelArn` · `external_id` — query `externalId` · `body` — JSON body
- **Returns (parsed)**: `PutAuditEventsResponse`
- **Returns (raw)**: `ApiResult[PutAuditEventsResponse, PutAuditEventsErrorBody]`
- **Error**: `PutAuditEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ChannelInsufficientPermission` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutAuditEventsRequest` | `amazon_cloudtrail/models/put_audit_events_request.py` |
| `PutAuditEventsRequestDict` | `amazon_cloudtrail/models/put_audit_events_request.py` |
| `PutAuditEventsResponse` | `amazon_cloudtrail/models/put_audit_events_response.py` |
| `PutAuditEventsErrorBody` | `amazon_cloudtrail/errors/put_audit_events_error.py` |
| `ChannelInsufficientPermission` | `amazon_cloudtrail/models/channel_insufficient_permission.py` |

### client.operations.put_event_configuration

- **Route**: `POST /#PutEventConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_event_configuration(x_amz_target: XAmzTargetPutEventConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutEventConfigurationErrorBody]`
- **Error**: `PutEventConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutEventConfigurationOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_put_event_configuration.py` |
| `PutEventConfigurationErrorBody` | `amazon_cloudtrail/errors/put_event_configuration_error.py` |

### client.operations.put_event_selectors

- **Route**: `POST /#PutEventSelectors`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_event_selectors(x_amz_target: XAmzTargetPutEventSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutEventSelectorsErrorBody]`
- **Error**: `PutEventSelectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutEventSelectorsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_put_event_selectors.py` |
| `PutEventSelectorsErrorBody` | `amazon_cloudtrail/errors/put_event_selectors_error.py` |

### client.operations.put_insight_selectors

- **Route**: `POST /#PutInsightSelectors`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_insight_selectors(x_amz_target: XAmzTargetPutInsightSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutInsightSelectorsErrorBody]`
- **Error**: `PutInsightSelectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutInsightSelectorsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_put_insight_selectors.py` |
| `PutInsightSelectorsErrorBody` | `amazon_cloudtrail/errors/put_insight_selectors_error.py` |

### client.operations.register_organization_delegated_admin

- **Route**: `POST /#RegisterOrganizationDelegatedAdmin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_organization_delegated_admin(x_amz_target: XAmzTargetRegisterOrganizationDelegatedAdminOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterOrganizationDelegatedAdminErrorBody]`
- **Error**: `RegisterOrganizationDelegatedAdminErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterOrganizationDelegatedAdminOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_register_organization_delegated_admin.py` |
| `RegisterOrganizationDelegatedAdminErrorBody` | `amazon_cloudtrail/errors/register_organization_delegated_admin_error.py` |

### client.operations.search_sample_queries

- **Route**: `POST /#SearchSampleQueries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_sample_queries(x_amz_target: XAmzTargetSearchSampleQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SearchSampleQueriesErrorBody]`
- **Error**: `SearchSampleQueriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSearchSampleQueriesOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_search_sample_queries.py` |
| `SearchSampleQueriesErrorBody` | `amazon_cloudtrail/errors/search_sample_queries_error.py` |

### client.operations.start_dashboard_refresh

- **Route**: `POST /#StartDashboardRefresh`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_dashboard_refresh(x_amz_target: XAmzTargetStartDashboardRefreshOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartDashboardRefreshErrorBody]`
- **Error**: `StartDashboardRefreshErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartDashboardRefreshOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_start_dashboard_refresh.py` |
| `StartDashboardRefreshErrorBody` | `amazon_cloudtrail/errors/start_dashboard_refresh_error.py` |

### client.operations.start_event_data_store_ingestion

- **Route**: `POST /#StartEventDataStoreIngestion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_event_data_store_ingestion(x_amz_target: XAmzTargetStartEventDataStoreIngestionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartEventDataStoreIngestionErrorBody]`
- **Error**: `StartEventDataStoreIngestionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartEventDataStoreIngestionOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_start_event_data_store_ingestion.py` |
| `StartEventDataStoreIngestionErrorBody` | `amazon_cloudtrail/errors/start_event_data_store_ingestion_error.py` |

### client.operations.start_logging

- **Route**: `POST /#StartLogging`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_logging(x_amz_target: XAmzTargetStartLoggingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartLoggingErrorBody]`
- **Error**: `StartLoggingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartLoggingOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_start_logging.py` |
| `StartLoggingErrorBody` | `amazon_cloudtrail/errors/start_logging_error.py` |

### client.operations.stop_event_data_store_ingestion

- **Route**: `POST /#StopEventDataStoreIngestion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_event_data_store_ingestion(x_amz_target: XAmzTargetStopEventDataStoreIngestionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopEventDataStoreIngestionErrorBody]`
- **Error**: `StopEventDataStoreIngestionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopEventDataStoreIngestionOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_stop_event_data_store_ingestion.py` |
| `StopEventDataStoreIngestionErrorBody` | `amazon_cloudtrail/errors/stop_event_data_store_ingestion_error.py` |

### client.operations.stop_logging

- **Route**: `POST /#StopLogging`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_logging(x_amz_target: XAmzTargetStopLoggingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopLoggingErrorBody]`
- **Error**: `StopLoggingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopLoggingOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_stop_logging.py` |
| `StopLoggingErrorBody` | `amazon_cloudtrail/errors/stop_logging_error.py` |

