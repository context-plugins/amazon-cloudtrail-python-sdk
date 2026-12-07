<!-- Generated file — do not edit; regenerated with the SDK. -->

# Trails — operations

Accessor: `client.trails` · Source: `amazon_cloudtrail/apis/trails.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.trails.create_trail

- **Route**: `POST /#CreateTrail`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_trail(x_amz_target: XAmzTargetAwsCloudTrailTrailsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTrailErrorBody]`
- **Error**: `CreateTrailErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudTrailTrailsApiOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_trails_api.py` |
| `CreateTrailErrorBody` | `amazon_cloudtrail/errors/create_trail_error.py` |

### client.trails.delete_trail

- **Route**: `POST /#DeleteTrail`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_trail(x_amz_target: XAmzTargetDeleteTrailOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTrailErrorBody]`
- **Error**: `DeleteTrailErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTrailOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_delete_trail.py` |
| `DeleteTrailErrorBody` | `amazon_cloudtrail/errors/delete_trail_error.py` |

### client.trails.describe_trails

- **Route**: `POST /#DescribeTrails`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_trails(x_amz_target: XAmzTargetDescribeTrailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTrailsErrorBody]`
- **Error**: `DescribeTrailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTrailsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_describe_trails.py` |
| `DescribeTrailsErrorBody` | `amazon_cloudtrail/errors/describe_trails_error.py` |

### client.trails.get_trail

- **Route**: `POST /#GetTrail`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_trail(x_amz_target: XAmzTargetGetTrailOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTrailErrorBody]`
- **Error**: `GetTrailErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTrailOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_get_trail.py` |
| `GetTrailErrorBody` | `amazon_cloudtrail/errors/get_trail_error.py` |

### client.trails.list_trails

- **Route**: `POST /#ListTrails`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_trails(x_amz_target: XAmzTargetListTrailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTrailsErrorBody]`
- **Error**: `ListTrailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTrailsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_trails.py` |
| `ListTrailsErrorBody` | `amazon_cloudtrail/errors/list_trails_error.py` |

### client.trails.update_trail

- **Route**: `POST /#UpdateTrail`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_trail(x_amz_target: XAmzTargetUpdateTrailOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTrailErrorBody]`
- **Error**: `UpdateTrailErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTrailOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_update_trail.py` |
| `UpdateTrailErrorBody` | `amazon_cloudtrail/errors/update_trail_error.py` |

