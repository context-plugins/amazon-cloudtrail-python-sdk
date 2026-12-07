<!-- Generated file — do not edit; regenerated with the SDK. -->

# ChannelApi — operations

Accessor: `client.channel_api` · Source: `amazon_cloudtrail/apis/channel_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.channel_api.create_channel

- **Route**: `POST /#CreateChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_channel(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateChannelErrorBody]`
- **Error**: `CreateChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_cloudtrail/models/enums/x_amz_target.py` |
| `CreateChannelErrorBody` | `amazon_cloudtrail/errors/create_channel_error.py` |

### client.channel_api.delete_channel

- **Route**: `POST /#DeleteChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_channel(x_amz_target: XAmzTargetDeleteChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteChannelErrorBody]`
- **Error**: `DeleteChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteChannelOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_delete_channel.py` |
| `DeleteChannelErrorBody` | `amazon_cloudtrail/errors/delete_channel_error.py` |

### client.channel_api.get_channel

- **Route**: `POST /#GetChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_channel(x_amz_target: XAmzTargetGetChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetChannelErrorBody]`
- **Error**: `GetChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetChannelOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_get_channel.py` |
| `GetChannelErrorBody` | `amazon_cloudtrail/errors/get_channel_error.py` |

### client.channel_api.list_channels

- **Route**: `POST /#ListChannels`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_channels(x_amz_target: XAmzTargetListChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListChannelsErrorBody]`
- **Error**: `ListChannelsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListChannelsOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_list_channels.py` |
| `ListChannelsErrorBody` | `amazon_cloudtrail/errors/list_channels_error.py` |

### client.channel_api.update_channel

- **Route**: `POST /#UpdateChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_channel(x_amz_target: XAmzTargetUpdateChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateChannelErrorBody]`
- **Error**: `UpdateChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateChannelOrStr` | `amazon_cloudtrail/models/enums/x_amz_target_update_channel.py` |
| `UpdateChannelErrorBody` | `amazon_cloudtrail/errors/update_channel_error.py` |

