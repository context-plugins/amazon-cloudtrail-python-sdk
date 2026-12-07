<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventDataStores — operations

Accessor: `client.event_data_stores` · Source: `amazon_cloudtrail/apis/event_data_stores.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_data_stores.create_event_data_store

- **Route**: `POST /#CreateEventDataStore`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_event_data_store(x_amz_target: XAmzTargetAwsCloudTrailEventDataStoresApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEventDataStoreErrorBody]`
- **Error**: `CreateEventDataStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudTrailEventDataStoresApiOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_event_data_stores_api.py` |
| `CreateEventDataStoreErrorBody` | `amazon_cloudtrail/errors/create_event_data_store_error.py` |

### client.event_data_stores.delete_event_data_store

- **Route**: `POST /#DeleteEventDataStore`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_event_data_store(x_amz_target: XAmzTargetDeleteEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEventDataStoreErrorBody]`
- **Error**: `DeleteEventDataStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEventDataStoreOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_delete_event_data_store.py` |
| `DeleteEventDataStoreErrorBody` | `amazon_cloudtrail/errors/delete_event_data_store_error.py` |

### client.event_data_stores.get_event_data_store

- **Route**: `POST /#GetEventDataStore`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_event_data_store(x_amz_target: XAmzTargetGetEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEventDataStoreErrorBody]`
- **Error**: `GetEventDataStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEventDataStoreOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_get_event_data_store.py` |
| `GetEventDataStoreErrorBody` | `amazon_cloudtrail/errors/get_event_data_store_error.py` |

### client.event_data_stores.list_event_data_stores

- **Route**: `POST /#ListEventDataStores`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_event_data_stores(x_amz_target: XAmzTargetListEventDataStoresOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEventDataStoresErrorBody]`
- **Error**: `ListEventDataStoresErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEventDataStoresOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_event_data_stores.py` |
| `ListEventDataStoresErrorBody` | `amazon_cloudtrail/errors/list_event_data_stores_error.py` |

### client.event_data_stores.restore_event_data_store

- **Route**: `POST /#RestoreEventDataStore`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_event_data_store(x_amz_target: XAmzTargetRestoreEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreEventDataStoreErrorBody]`
- **Error**: `RestoreEventDataStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRestoreEventDataStoreOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_restore_event_data_store.py` |
| `RestoreEventDataStoreErrorBody` | `amazon_cloudtrail/errors/restore_event_data_store_error.py` |

### client.event_data_stores.update_event_data_store

- **Route**: `POST /#UpdateEventDataStore`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_event_data_store(x_amz_target: XAmzTargetUpdateEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEventDataStoreErrorBody]`
- **Error**: `UpdateEventDataStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEventDataStoreOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_update_event_data_store.py` |
| `UpdateEventDataStoreErrorBody` | `amazon_cloudtrail/errors/update_event_data_store_error.py` |

