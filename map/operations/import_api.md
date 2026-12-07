<!-- Generated file — do not edit; regenerated with the SDK. -->

# ImportApi — operations

Accessor: `client.import_api` · Source: `amazon_cloudtrail/apis/import_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.import_api.get_import

- **Route**: `POST /#GetImport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_import(x_amz_target: XAmzTargetAwsCloudTrailImportApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetImportErrorBody]`
- **Error**: `GetImportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudTrailImportApiOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_import_api.py` |
| `GetImportErrorBody` | `amazon_cloudtrail/errors/get_import_error.py` |

### client.import_api.list_imports

- **Route**: `POST /#ListImports`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_imports(x_amz_target: XAmzTargetListImportsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListImportsErrorBody]`
- **Error**: `ListImportsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListImportsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_imports.py` |
| `ListImportsErrorBody` | `amazon_cloudtrail/errors/list_imports_error.py` |

### client.import_api.start_import

- **Route**: `POST /#StartImport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_import(x_amz_target: XAmzTargetStartImportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartImportErrorBody]`
- **Error**: `StartImportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartImportOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_start_import.py` |
| `StartImportErrorBody` | `amazon_cloudtrail/errors/start_import_error.py` |

### client.import_api.stop_import

- **Route**: `POST /#StopImport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_import(x_amz_target: XAmzTargetStopImportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopImportErrorBody]`
- **Error**: `StopImportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopImportOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_stop_import.py` |
| `StopImportErrorBody` | `amazon_cloudtrail/errors/stop_import_error.py` |

