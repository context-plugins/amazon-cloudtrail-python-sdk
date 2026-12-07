<!-- Generated file — do not edit; regenerated with the SDK. -->

# QueryApi — operations

Accessor: `client.query_api` · Source: `amazon_cloudtrail/apis/query_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.query_api.cancel_query

- **Route**: `POST /#CancelQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_query(x_amz_target: XAmzTargetAwsCloudTrailQueryApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelQueryErrorBody]`
- **Error**: `CancelQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudTrailQueryApiOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_query_api.py` |
| `CancelQueryErrorBody` | `amazon_cloudtrail/errors/cancel_query_error.py` |

### client.query_api.describe_query

- **Route**: `POST /#DescribeQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_query(x_amz_target: XAmzTargetDescribeQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeQueryErrorBody]`
- **Error**: `DescribeQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeQueryOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_describe_query.py` |
| `DescribeQueryErrorBody` | `amazon_cloudtrail/errors/describe_query_error.py` |

### client.query_api.generate_query

- **Route**: `POST /#GenerateQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def generate_query(x_amz_target: XAmzTargetGenerateQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateQueryErrorBody]`
- **Error**: `GenerateQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGenerateQueryOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_generate_query.py` |
| `GenerateQueryErrorBody` | `amazon_cloudtrail/errors/generate_query_error.py` |

### client.query_api.list_queries

- **Route**: `POST /#ListQueries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_queries(x_amz_target: XAmzTargetListQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListQueriesErrorBody]`
- **Error**: `ListQueriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListQueriesOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_queries.py` |
| `ListQueriesErrorBody` | `amazon_cloudtrail/errors/list_queries_error.py` |

### client.query_api.start_query

- **Route**: `POST /#StartQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_query(x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartQueryErrorBody]`
- **Error**: `StartQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartQueryOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_start_query.py` |
| `StartQueryErrorBody` | `amazon_cloudtrail/errors/start_query_error.py` |

