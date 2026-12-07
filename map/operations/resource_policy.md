<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourcePolicy — operations

Accessor: `client.resource_policy` · Source: `amazon_cloudtrail/apis/resource_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource_policy.delete_resource_policy

- **Route**: `POST /#DeleteResourcePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_resource_policy(x_amz_target: XAmzTargetAwsCloudTrailResourcePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteResourcePolicyErrorBody]`
- **Error**: `DeleteResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudTrailResourcePolicyApiOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_resource_policy_api.py` |
| `DeleteResourcePolicyErrorBody` | `amazon_cloudtrail/errors/delete_resource_policy_error.py` |

### client.resource_policy.get_resource_policy

- **Route**: `POST /#GetResourcePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_resource_policy(x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetResourcePolicyErrorBody]`
- **Error**: `GetResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetResourcePolicyOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_get_resource_policy.py` |
| `GetResourcePolicyErrorBody` | `amazon_cloudtrail/errors/get_resource_policy_error.py` |

### client.resource_policy.put_resource_policy

- **Route**: `POST /#PutResourcePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_resource_policy(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutResourcePolicyErrorBody]`
- **Error**: `PutResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutResourcePolicyOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_put_resource_policy.py` |
| `PutResourcePolicyErrorBody` | `amazon_cloudtrail/errors/put_resource_policy_error.py` |

