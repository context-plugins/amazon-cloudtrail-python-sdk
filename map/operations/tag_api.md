<!-- Generated file — do not edit; regenerated with the SDK. -->

# TagApi — operations

Accessor: `client.tag_api` · Source: `amazon_cloudtrail/apis/tag_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tag_api.add_tags

- **Route**: `POST /#AddTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_tags(x_amz_target: XAmzTargetAwsCloudTrailTagApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsErrorBody]`
- **Error**: `AddTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudTrailTagApiOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_tag_api.py` |
| `AddTagsErrorBody` | `amazon_cloudtrail/errors/add_tags_error.py` |

### client.tag_api.list_tags

- **Route**: `POST /#ListTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags(x_amz_target: XAmzTargetListTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsErrorBody]`
- **Error**: `ListTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_tags.py` |
| `ListTagsErrorBody` | `amazon_cloudtrail/errors/list_tags_error.py` |

### client.tag_api.remove_tags

- **Route**: `POST /#RemoveTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_tags(x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsErrorBody]`
- **Error**: `RemoveTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveTagsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_remove_tags.py` |
| `RemoveTagsErrorBody` | `amazon_cloudtrail/errors/remove_tags_error.py` |

