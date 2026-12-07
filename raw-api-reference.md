# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCloudtrailClient](amazon_cloudtrail/client.py)

## ChannelApi

> Source: [ChannelApi](amazon_cloudtrail/apis/channel_api.py)

<details>
<summary><code>def create_channel(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Creates a channel for CloudTrail to ingest events from a partner or external source. After you create a channel, a CloudTrail Lake event data store can log events from the partner or source that you specify.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.channel_api.with_raw_response.create_channel(XAmzTarget.CLOUD_TRAIL_20131101_CREATE_CHANNEL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateChannelErrorBody
```

**Async**

```python
result = await async_client.channel_api.with_raw_response.create_channel(XAmzTarget.CLOUD_TRAIL_20131101_CREATE_CHANNEL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_cloudtrail/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [CreateChannelErrorBody](amazon_cloudtrail/errors/create_channel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateChannelErrorBody](amazon_cloudtrail/errors/create_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_channel(x_amz_target: XAmzTargetDeleteChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Deletes a channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.channel_api.with_raw_response.delete_channel(
    XAmzTargetDeleteChannel.CLOUD_TRAIL_20131101_DELETE_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteChannelErrorBody
```

**Async**

```python
result = await async_client.channel_api.with_raw_response.delete_channel(
    XAmzTargetDeleteChannel.CLOUD_TRAIL_20131101_DELETE_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteChannelOrStr](amazon_cloudtrail/models/enums/x_amz_target_delete_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [DeleteChannelErrorBody](amazon_cloudtrail/errors/delete_channel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteChannelErrorBody](amazon_cloudtrail/errors/delete_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_channel(x_amz_target: XAmzTargetGetChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns information about a specific channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.channel_api.with_raw_response.get_channel(XAmzTargetGetChannel.CLOUD_TRAIL_20131101_GET_CHANNEL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetChannelErrorBody
```

**Async**

```python
result = await async_client.channel_api.with_raw_response.get_channel(
    XAmzTargetGetChannel.CLOUD_TRAIL_20131101_GET_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetChannelOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetChannelErrorBody](amazon_cloudtrail/errors/get_channel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetChannelErrorBody](amazon_cloudtrail/errors/get_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_channels(x_amz_target: XAmzTargetListChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListChannelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Lists the channels in the current account, and their source names.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.channel_api.with_raw_response.list_channels(XAmzTargetListChannels.CLOUD_TRAIL_20131101_LIST_CHANNELS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListChannelsErrorBody
```

**Async**

```python
result = await async_client.channel_api.with_raw_response.list_channels(
    XAmzTargetListChannels.CLOUD_TRAIL_20131101_LIST_CHANNELS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListChannelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListChannelsOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_channels.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListChannelsErrorBody](amazon_cloudtrail/errors/list_channels_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListChannelsErrorBody](amazon_cloudtrail/errors/list_channels_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_channel(x_amz_target: XAmzTargetUpdateChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Updates a channel specified by a required channel ARN or UUID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.channel_api.with_raw_response.update_channel(
    XAmzTargetUpdateChannel.CLOUD_TRAIL_20131101_UPDATE_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateChannelErrorBody
```

**Async**

```python
result = await async_client.channel_api.with_raw_response.update_channel(
    XAmzTargetUpdateChannel.CLOUD_TRAIL_20131101_UPDATE_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateChannelOrStr](amazon_cloudtrail/models/enums/x_amz_target_update_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [UpdateChannelErrorBody](amazon_cloudtrail/errors/update_channel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateChannelErrorBody](amazon_cloudtrail/errors/update_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Dashboard

> Source: [Dashboard](amazon_cloudtrail/apis/dashboard.py)

<details>
<summary><code>def create_dashboard(x_amz_target: XAmzTargetAwsCloudTrailDashboardApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Creates a custom dashboard or the Highlights dashboard. Custom dashboards - Custom dashboards allow you to query events in any event data store type. You can add up to 10 widgets to a custom dashboard. You can manually refresh a custom dashboard, or you can set a refresh schedule. Highlights dashboard - You can create the Highlights dashboard to see a summary of key user activities and API usage across all your event data stores. CloudTrail Lake manages the Highlights dashboard and refreshes the dashboard every 6 hours. To create the Highlights dashboard, you must set and enable a refresh schedule. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled refresh. CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide permissions, run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For more inform

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.create_dashboard(
    XAmzTargetAwsCloudTrailDashboardApi.CLOUD_TRAIL_20131101_CREATE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.create_dashboard(
    XAmzTargetAwsCloudTrailDashboardApi.CLOUD_TRAIL_20131101_CREATE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudTrailDashboardApiOrStr](amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_dashboard_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [CreateDashboardErrorBody](amazon_cloudtrail/errors/create_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDashboardErrorBody](amazon_cloudtrail/errors/create_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_dashboard(x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Deletes the specified dashboard. You cannot delete a dashboard that has termination protection enabled.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.delete_dashboard(
    XAmzTargetDeleteDashboard.CLOUD_TRAIL_20131101_DELETE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.delete_dashboard(
    XAmzTargetDeleteDashboard.CLOUD_TRAIL_20131101_DELETE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDashboardOrStr](amazon_cloudtrail/models/enums/x_amz_target_delete_dashboard.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [DeleteDashboardErrorBody](amazon_cloudtrail/errors/delete_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDashboardErrorBody](amazon_cloudtrail/errors/delete_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dashboard(x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns the specified dashboard.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.get_dashboard(XAmzTargetGetDashboard.CLOUD_TRAIL_20131101_GET_DASHBOARD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.get_dashboard(
    XAmzTargetGetDashboard.CLOUD_TRAIL_20131101_GET_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDashboardOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_dashboard.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetDashboardErrorBody](amazon_cloudtrail/errors/get_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDashboardErrorBody](amazon_cloudtrail/errors/get_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_dashboards(x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDashboardsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns information about all dashboards in the account, in the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.list_dashboards(
    XAmzTargetListDashboards.CLOUD_TRAIL_20131101_LIST_DASHBOARDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDashboardsErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.list_dashboards(
    XAmzTargetListDashboards.CLOUD_TRAIL_20131101_LIST_DASHBOARDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDashboardsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDashboardsOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_dashboards.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListDashboardsErrorBody](amazon_cloudtrail/errors/list_dashboards_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDashboardsErrorBody](amazon_cloudtrail/errors/list_dashboards_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_dashboard(x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Updates the specified dashboard. To set a refresh schedule, CloudTrail must be granted permissions to run the StartDashboardRefresh operation to refresh the dashboard on your behalf. To provide permissions, run the PutResourcePolicy operation to attach a resource-based policy to the dashboard. For more information, see Resource-based policy example for a dashboard in the CloudTrail User Guide. CloudTrail runs queries to populate the dashboard's widgets during a manual or scheduled refresh. CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide permissions, run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For more information, see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.update_dashboard(
    XAmzTargetUpdateDashboard.CLOUD_TRAIL_20131101_UPDATE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.update_dashboard(
    XAmzTargetUpdateDashboard.CLOUD_TRAIL_20131101_UPDATE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDashboardOrStr](amazon_cloudtrail/models/enums/x_amz_target_update_dashboard.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [UpdateDashboardErrorBody](amazon_cloudtrail/errors/update_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDashboardErrorBody](amazon_cloudtrail/errors/update_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventDataStores

> Source: [EventDataStores](amazon_cloudtrail/apis/event_data_stores.py)

<details>
<summary><code>def create_event_data_store(x_amz_target: XAmzTargetAwsCloudTrailEventDataStoresApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEventDataStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Creates a new event data store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_data_stores.with_raw_response.create_event_data_store(
    XAmzTargetAwsCloudTrailEventDataStoresApi.CLOUD_TRAIL_20131101_CREATE_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventDataStoreErrorBody
```

**Async**

```python
result = await async_client.event_data_stores.with_raw_response.create_event_data_store(
    XAmzTargetAwsCloudTrailEventDataStoresApi.CLOUD_TRAIL_20131101_CREATE_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventDataStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudTrailEventDataStoresApiOrStr](amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_event_data_stores_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [CreateEventDataStoreErrorBody](amazon_cloudtrail/errors/create_event_data_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEventDataStoreErrorBody](amazon_cloudtrail/errors/create_event_data_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_event_data_store(x_amz_target: XAmzTargetDeleteEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventDataStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Disables the event data store specified by EventDataStore, which accepts an event data store ARN. After you run DeleteEventDataStore, the event data store enters a PENDING_DELETION state, and is automatically deleted after a wait period of seven days. TerminationProtectionEnabled must be set to False on the event data store and the FederationStatus must be DISABLED. You cannot delete an event data store if TerminationProtectionEnabled is True or the FederationStatus is ENABLED. After you run DeleteEventDataStore on an event data store, you cannot run ListQueries, DescribeQuery, or GetQueryResults on queries that are using an event data store in a PENDING_DELETION state. An event data store in the PENDING_DELETION state does not incur costs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_data_stores.with_raw_response.delete_event_data_store(
    XAmzTargetDeleteEventDataStore.CLOUD_TRAIL_20131101_DELETE_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventDataStoreErrorBody
```

**Async**

```python
result = await async_client.event_data_stores.with_raw_response.delete_event_data_store(
    XAmzTargetDeleteEventDataStore.CLOUD_TRAIL_20131101_DELETE_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventDataStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEventDataStoreOrStr](amazon_cloudtrail/models/enums/x_amz_target_delete_event_data_store.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [DeleteEventDataStoreErrorBody](amazon_cloudtrail/errors/delete_event_data_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventDataStoreErrorBody](amazon_cloudtrail/errors/delete_event_data_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event_data_store(x_amz_target: XAmzTargetGetEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEventDataStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns information about an event data store specified as either an ARN or the ID portion of the ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_data_stores.with_raw_response.get_event_data_store(
    XAmzTargetGetEventDataStore.CLOUD_TRAIL_20131101_GET_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventDataStoreErrorBody
```

**Async**

```python
result = await async_client.event_data_stores.with_raw_response.get_event_data_store(
    XAmzTargetGetEventDataStore.CLOUD_TRAIL_20131101_GET_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventDataStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEventDataStoreOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_event_data_store.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetEventDataStoreErrorBody](amazon_cloudtrail/errors/get_event_data_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEventDataStoreErrorBody](amazon_cloudtrail/errors/get_event_data_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_data_stores(x_amz_target: XAmzTargetListEventDataStoresOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEventDataStoresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns information about all event data stores in the account, in the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_data_stores.with_raw_response.list_event_data_stores(
    XAmzTargetListEventDataStores.CLOUD_TRAIL_20131101_LIST_EVENT_DATA_STORES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventDataStoresErrorBody
```

**Async**

```python
result = await async_client.event_data_stores.with_raw_response.list_event_data_stores(
    XAmzTargetListEventDataStores.CLOUD_TRAIL_20131101_LIST_EVENT_DATA_STORES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventDataStoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEventDataStoresOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_event_data_stores.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListEventDataStoresErrorBody](amazon_cloudtrail/errors/list_event_data_stores_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEventDataStoresErrorBody](amazon_cloudtrail/errors/list_event_data_stores_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_event_data_store(x_amz_target: XAmzTargetRestoreEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreEventDataStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Restores a deleted event data store specified by EventDataStore, which accepts an event data store ARN. You can only restore a deleted event data store within the seven-day wait period after deletion. Restoring an event data store can take several minutes, depending on the size of the event data store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_data_stores.with_raw_response.restore_event_data_store(
    XAmzTargetRestoreEventDataStore.CLOUD_TRAIL_20131101_RESTORE_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreEventDataStoreErrorBody
```

**Async**

```python
result = await async_client.event_data_stores.with_raw_response.restore_event_data_store(
    XAmzTargetRestoreEventDataStore.CLOUD_TRAIL_20131101_RESTORE_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreEventDataStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRestoreEventDataStoreOrStr](amazon_cloudtrail/models/enums/x_amz_target_restore_event_data_store.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [RestoreEventDataStoreErrorBody](amazon_cloudtrail/errors/restore_event_data_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreEventDataStoreErrorBody](amazon_cloudtrail/errors/restore_event_data_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_event_data_store(x_amz_target: XAmzTargetUpdateEventDataStoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateEventDataStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Updates an event data store. The required EventDataStore value is an ARN or the ID portion of the ARN. Other parameters are optional, but at least one optional parameter must be specified, or CloudTrail throws an error. RetentionPeriod is in days, and valid values are integers between 7 and 3653 if the BillingMode is set to EXTENDABLE_RETENTION_PRICING, or between 7 and 2557 if BillingMode is set to FIXED_RETENTION_PRICING. By default, TerminationProtection is enabled. For event data stores for CloudTrail events, AdvancedEventSelectors includes or excludes management, data, or network activity events in your event data store. For more information about AdvancedEventSelectors, see AdvancedEventSelectors. For event data stores for CloudTrail Insights events, Config configuration items, Audit Manager evidence, or non-Amazon Web Services events, AdvancedEventSelectors includes events of that type in your event data s

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_data_stores.with_raw_response.update_event_data_store(
    XAmzTargetUpdateEventDataStore.CLOUD_TRAIL_20131101_UPDATE_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventDataStoreErrorBody
```

**Async**

```python
result = await async_client.event_data_stores.with_raw_response.update_event_data_store(
    XAmzTargetUpdateEventDataStore.CLOUD_TRAIL_20131101_UPDATE_EVENT_DATA_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventDataStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEventDataStoreOrStr](amazon_cloudtrail/models/enums/x_amz_target_update_event_data_store.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [UpdateEventDataStoreErrorBody](amazon_cloudtrail/errors/update_event_data_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateEventDataStoreErrorBody](amazon_cloudtrail/errors/update_event_data_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Events

> Source: [Events](amazon_cloudtrail/apis/events.py)

<details>
<summary><code>def lookup_events(x_amz_target: XAmzTargetAwsCloudTrailEventsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, LookupEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Looks up management events or CloudTrail Insights events that are captured by CloudTrail. You can look up events that occurred in a Region within the last 90 days. LookupEvents returns recent Insights events for trails that enable Insights. To view Insights events for an event data store, you can run queries on your Insights event data store, and you can also view the Lake dashboard for Insights. Lookup supports the following attributes for management events: Amazon Web Services access key Event ID Event name Event source Read only Resource name Resource type User name Lookup supports the following attributes for Insights events: Event ID Event name Event source All attributes are optional. The default number of results returned is 50, with a maximum of 50 possible. The response includes a token that you can use to get the next page of results. The rate of lookup requests is limited to two per second, per account, per Region. If this limit is exceeded, a throttling error occurs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.lookup_events(
    XAmzTargetAwsCloudTrailEventsApi.CLOUD_TRAIL_20131101_LOOKUP_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupEventsErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.lookup_events(
    XAmzTargetAwsCloudTrailEventsApi.CLOUD_TRAIL_20131101_LOOKUP_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudTrailEventsApiOrStr](amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_events_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [LookupEventsErrorBody](amazon_cloudtrail/errors/lookup_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[LookupEventsErrorBody](amazon_cloudtrail/errors/lookup_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ImportApi

> Source: [ImportApi](amazon_cloudtrail/apis/import_api.py)

<details>
<summary><code>def get_import(x_amz_target: XAmzTargetAwsCloudTrailImportApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetImportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns information about a specific import.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.get_import(
    XAmzTargetAwsCloudTrailImportApi.CLOUD_TRAIL_20131101_GET_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImportErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.get_import(
    XAmzTargetAwsCloudTrailImportApi.CLOUD_TRAIL_20131101_GET_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudTrailImportApiOrStr](amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_import_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetImportErrorBody](amazon_cloudtrail/errors/get_import_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetImportErrorBody](amazon_cloudtrail/errors/get_import_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_imports(x_amz_target: XAmzTargetListImportsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListImportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns information on all imports, or a select set of imports by ImportStatus or Destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.list_imports(XAmzTargetListImports.CLOUD_TRAIL_20131101_LIST_IMPORTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImportsErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.list_imports(
    XAmzTargetListImports.CLOUD_TRAIL_20131101_LIST_IMPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListImportsOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_imports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListImportsErrorBody](amazon_cloudtrail/errors/list_imports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListImportsErrorBody](amazon_cloudtrail/errors/list_imports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_import(x_amz_target: XAmzTargetStartImportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartImportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Starts an import of logged trail events from a source S3 bucket to a destination event data store. By default, CloudTrail only imports events contained in the S3 bucket's CloudTrail prefix and the prefixes inside the CloudTrail prefix, and does not check prefixes for other Amazon Web Services services. If you want to import CloudTrail events contained in another prefix, you must include the prefix in the S3LocationUri. For more considerations about importing trail events, see Considerations for copying trail events in the CloudTrail User Guide. When you start a new import, the Destinations and ImportSource parameters are required. Before starting a new import, disable any access control lists (ACLs) attached to the source S3 bucket. For more information about disabling ACLs, see Controlling ownership of objects and disabling ACLs for your bucket. When you retry an import, the ImportID parameter is required. If th

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.start_import(XAmzTargetStartImport.CLOUD_TRAIL_20131101_START_IMPORT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartImportErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.start_import(
    XAmzTargetStartImport.CLOUD_TRAIL_20131101_START_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartImportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartImportOrStr](amazon_cloudtrail/models/enums/x_amz_target_start_import.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [StartImportErrorBody](amazon_cloudtrail/errors/start_import_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartImportErrorBody](amazon_cloudtrail/errors/start_import_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_import(x_amz_target: XAmzTargetStopImportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopImportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Stops a specified import.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.stop_import(XAmzTargetStopImport.CLOUD_TRAIL_20131101_STOP_IMPORT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopImportErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.stop_import(
    XAmzTargetStopImport.CLOUD_TRAIL_20131101_STOP_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopImportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopImportOrStr](amazon_cloudtrail/models/enums/x_amz_target_stop_import.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [StopImportErrorBody](amazon_cloudtrail/errors/stop_import_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopImportErrorBody](amazon_cloudtrail/errors/stop_import_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_cloudtrail/apis/operations.py)

<details>
<summary><code>def deregister_organization_delegated_admin(x_amz_target: XAmzTargetDeregisterOrganizationDelegatedAdminOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterOrganizationDelegatedAdminErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes CloudTrail delegated administrator permissions from a member account in an organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.deregister_organization_delegated_admin(
    XAmzTargetDeregisterOrganizationDelegatedAdmin.CLOUD_TRAIL_20131101_DEREGISTER_ORGANIZATION_DELEGATED_ADMIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterOrganizationDelegatedAdminErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.deregister_organization_delegated_admin(
    XAmzTargetDeregisterOrganizationDelegatedAdmin.CLOUD_TRAIL_20131101_DEREGISTER_ORGANIZATION_DELEGATED_ADMIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterOrganizationDelegatedAdminErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeregisterOrganizationDelegatedAdminOrStr](amazon_cloudtrail/models/enums/x_amz_target_deregister_organization_delegated_admin.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [DeregisterOrganizationDelegatedAdminErrorBody](amazon_cloudtrail/errors/deregister_organization_delegated_admin_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterOrganizationDelegatedAdminErrorBody](amazon_cloudtrail/errors/deregister_organization_delegated_admin_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_federation(x_amz_target: XAmzTargetDisableFederationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableFederationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Disables Lake query federation on the specified event data store. When you disable federation, CloudTrail disables the integration with Glue, Lake Formation, and Amazon Athena. After disabling Lake query federation, you can no longer query your event data in Amazon Athena. No CloudTrail Lake data is deleted when you disable federation and you can continue to run queries in CloudTrail Lake.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disable_federation(
    XAmzTargetDisableFederation.CLOUD_TRAIL_20131101_DISABLE_FEDERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableFederationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disable_federation(
    XAmzTargetDisableFederation.CLOUD_TRAIL_20131101_DISABLE_FEDERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableFederationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableFederationOrStr](amazon_cloudtrail/models/enums/x_amz_target_disable_federation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [DisableFederationErrorBody](amazon_cloudtrail/errors/disable_federation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableFederationErrorBody](amazon_cloudtrail/errors/disable_federation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_federation(x_amz_target: XAmzTargetEnableFederationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableFederationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Enables Lake query federation on the specified event data store. Federating an event data store lets you view the metadata associated with the event data store in the Glue Data Catalog and run SQL queries against your event data using Amazon Athena. The table metadata stored in the Glue Data Catalog lets the Athena query engine know how to find, read, and process the data that you want to query. When you enable Lake query federation, CloudTrail creates a managed database named aws:cloudtrail (if the database doesn't already exist) and a managed federated table in the Glue Data Catalog. The event data store ID is used for the table name. CloudTrail registers the role ARN and event data store in Lake Formation, the service responsible for allowing fine-grained access control of the federated resources in the Glue Data Catalog. For more information about Lake query federation, see Federate an event data store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.enable_federation(
    XAmzTargetEnableFederation.CLOUD_TRAIL_20131101_ENABLE_FEDERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableFederationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.enable_federation(
    XAmzTargetEnableFederation.CLOUD_TRAIL_20131101_ENABLE_FEDERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableFederationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableFederationOrStr](amazon_cloudtrail/models/enums/x_amz_target_enable_federation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [EnableFederationErrorBody](amazon_cloudtrail/errors/enable_federation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableFederationErrorBody](amazon_cloudtrail/errors/enable_federation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event_configuration(x_amz_target: XAmzTargetGetEventConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEventConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the current event configuration settings for the specified event data store or trail. The response includes maximum event size configuration, the context key selectors configured for the event data store, and any aggregation settings configured for the trail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_event_configuration(
    XAmzTargetGetEventConfiguration.CLOUD_TRAIL_20131101_GET_EVENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_event_configuration(
    XAmzTargetGetEventConfiguration.CLOUD_TRAIL_20131101_GET_EVENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEventConfigurationOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_event_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetEventConfigurationErrorBody](amazon_cloudtrail/errors/get_event_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEventConfigurationErrorBody](amazon_cloudtrail/errors/get_event_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event_selectors(x_amz_target: XAmzTargetGetEventSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEventSelectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the settings for the event selectors that you configured for your trail. The information returned for your event selectors includes the following: If your event selector includes read-only events, write-only events, or all events. This applies to management events, data events, and network activity events. If your event selector includes management events. If your event selector includes network activity events, the event sources for which you are logging network activity events. If your event selector includes data events, the resources on which you are logging data events. For more information about logging management, data, and network activity events, see the following topics in the CloudTrail User Guide: Logging management events Logging data events Logging network activity events

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_event_selectors(
    XAmzTargetGetEventSelectors.CLOUD_TRAIL_20131101_GET_EVENT_SELECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventSelectorsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_event_selectors(
    XAmzTargetGetEventSelectors.CLOUD_TRAIL_20131101_GET_EVENT_SELECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventSelectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEventSelectorsOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_event_selectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetEventSelectorsErrorBody](amazon_cloudtrail/errors/get_event_selectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEventSelectorsErrorBody](amazon_cloudtrail/errors/get_event_selectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_insight_selectors(x_amz_target: XAmzTargetGetInsightSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInsightSelectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the settings for the Insights event selectors that you configured for your trail or event data store. GetInsightSelectors shows if CloudTrail Insights logging is enabled and which Insights types are configured with corresponding event categories. If you run GetInsightSelectors on a trail or event data store that does not have Insights events enabled, the operation throws the exception InsightNotEnabledException Specify either the EventDataStore parameter to get Insights event selectors for an event data store, or the TrailName parameter to the get Insights event selectors for a trail. You cannot specify these parameters together. For more information, see Working with CloudTrail Insights in the CloudTrail User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_insight_selectors(
    XAmzTargetGetInsightSelectors.CLOUD_TRAIL_20131101_GET_INSIGHT_SELECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInsightSelectorsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_insight_selectors(
    XAmzTargetGetInsightSelectors.CLOUD_TRAIL_20131101_GET_INSIGHT_SELECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInsightSelectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInsightSelectorsOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_insight_selectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetInsightSelectorsErrorBody](amazon_cloudtrail/errors/get_insight_selectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInsightSelectorsErrorBody](amazon_cloudtrail/errors/get_insight_selectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_query_results(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetQueryResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Gets event data results of a query. You must specify the QueryID value returned by the StartQuery operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_query_results(
    XAmzTargetGetQueryResults.CLOUD_TRAIL_20131101_GET_QUERY_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResultsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_query_results(
    XAmzTargetGetQueryResults.CLOUD_TRAIL_20131101_GET_QUERY_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetQueryResultsOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_query_results.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetQueryResultsErrorBody](amazon_cloudtrail/errors/get_query_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetQueryResultsErrorBody](amazon_cloudtrail/errors/get_query_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trail_status(x_amz_target: XAmzTargetGetTrailStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTrailStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a JSON-formatted list of information about the specified trail. Fields include information on delivery errors, Amazon SNS and Amazon S3 errors, and start and stop logging times for each trail. This operation returns trail status from a single Region. To return trail status from all Regions, you must call the operation on each Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_trail_status(
    XAmzTargetGetTrailStatus.CLOUD_TRAIL_20131101_GET_TRAIL_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrailStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_trail_status(
    XAmzTargetGetTrailStatus.CLOUD_TRAIL_20131101_GET_TRAIL_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrailStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTrailStatusOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_trail_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetTrailStatusErrorBody](amazon_cloudtrail/errors/get_trail_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTrailStatusErrorBody](amazon_cloudtrail/errors/get_trail_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_import_failures(x_amz_target: XAmzTargetListImportFailuresOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListImportFailuresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns a list of failures for the specified import.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_import_failures(
    XAmzTargetListImportFailures.CLOUD_TRAIL_20131101_LIST_IMPORT_FAILURES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImportFailuresErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_import_failures(
    XAmzTargetListImportFailures.CLOUD_TRAIL_20131101_LIST_IMPORT_FAILURES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImportFailuresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListImportFailuresOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_import_failures.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListImportFailuresErrorBody](amazon_cloudtrail/errors/list_import_failures_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListImportFailuresErrorBody](amazon_cloudtrail/errors/list_import_failures_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_insights_data(x_amz_target: XAmzTargetListInsightsDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListInsightsDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Insights events generated on a trail that logs data events. You can list Insights events that occurred in a Region within the last 90 days. ListInsightsData supports the following Dimensions for Insights events: Event ID Event name Event source All dimensions are optional. The default number of results returned is 50, with a maximum of 50 possible. The response includes a token that you can use to get the next page of results. The rate of ListInsightsData requests is limited to two per second, per account, per Region. If this limit is exceeded, a throttling error occurs. For data event Insights on organization trails, only the management account and delegated administrator accounts can call ListInsightsData. For these callers, the API returns Insights events only for the caller's own account. Member accounts cannot call this API on organization trails.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_insights_data(
    XAmzTargetListInsightsData.CLOUD_TRAIL_20131101_LIST_INSIGHTS_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInsightsDataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_insights_data(
    XAmzTargetListInsightsData.CLOUD_TRAIL_20131101_LIST_INSIGHTS_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInsightsDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInsightsDataOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_insights_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListInsightsDataErrorBody](amazon_cloudtrail/errors/list_insights_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListInsightsDataErrorBody](amazon_cloudtrail/errors/list_insights_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_insights_metric_data(x_amz_target: XAmzTargetListInsightsMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListInsightsMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Insights metrics data for trails that have enabled Insights. The request must include the EventSource, EventName, and InsightType parameters. If the InsightType is set to ApiErrorRateInsight, the request must also include the ErrorCode parameter. The following are the available time periods for ListInsightsMetricData. Each cutoff is inclusive. Data points with a period of 60 seconds (1-minute) are available for 15 days. Data points with a period of 300 seconds (5-minute) are available for 63 days. Data points with a period of 3600 seconds (1 hour) are available for 90 days. To use ListInsightsMetricData operation, you must have the following permissions: If ListInsightsMetricData is invoked with TrailName parameter, access to the ListInsightsMetricData API operation is linked to the cloudtrail:LookupEvents action and cloudtrail:ListInsightsData. To use this operation, you must have permissions to perform the cloudtrail:LookupEvents and cloudtrail:ListInsightsData action on the specific trail. If ListInsightsMetricData is invoked without TrailName parameter, access to the ListInsightsMetricData API operation is linked to the cloudtrail:LookupEvents action only. To use this o

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_insights_metric_data(
    XAmzTargetListInsightsMetricData.CLOUD_TRAIL_20131101_LIST_INSIGHTS_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInsightsMetricDataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_insights_metric_data(
    XAmzTargetListInsightsMetricData.CLOUD_TRAIL_20131101_LIST_INSIGHTS_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInsightsMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInsightsMetricDataOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_insights_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListInsightsMetricDataErrorBody](amazon_cloudtrail/errors/list_insights_metric_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListInsightsMetricDataErrorBody](amazon_cloudtrail/errors/list_insights_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_public_keys(x_amz_target: XAmzTargetListPublicKeysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPublicKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all public keys whose private keys were used to sign the digest files within the specified time range. The public key is needed to validate digest files that were signed with its corresponding private key. CloudTrail uses different private and public key pairs per Region. Each digest file is signed with a private key unique to its Region. When you validate a digest file from a specific Region, you must look in the same Region for its corresponding public key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_public_keys(
    XAmzTargetListPublicKeys.CLOUD_TRAIL_20131101_LIST_PUBLIC_KEYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPublicKeysErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_public_keys(
    XAmzTargetListPublicKeys.CLOUD_TRAIL_20131101_LIST_PUBLIC_KEYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPublicKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPublicKeysOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_public_keys.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListPublicKeysErrorBody](amazon_cloudtrail/errors/list_public_keys_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPublicKeysErrorBody](amazon_cloudtrail/errors/list_public_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def lookup_events2(x_amz_target: XAmzTargetAwsCloudTrailEventsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, LookupEvents2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Looks up management events or CloudTrail Insights events that are captured by CloudTrail. You can look up events that occurred in a Region within the last 90 days. LookupEvents returns recent Insights events for trails that enable Insights. To view Insights events for an event data store, you can run queries on your Insights event data store, and you can also view the Lake dashboard for Insights. Lookup supports the following attributes for management events: Amazon Web Services access key Event ID Event name Event source Read only Resource name Resource type User name Lookup supports the following attributes for Insights events: Event ID Event name Event source All attributes are optional. The default number of results returned is 50, with a maximum of 50 possible. The response includes a token that you can use to get the next page of results. The rate of lookup requests is limited to two per second, per account, per Region. If this limit is exceeded, a throttling error occurs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.lookup_events2(
    XAmzTargetAwsCloudTrailEventsApi.CLOUD_TRAIL_20131101_LOOKUP_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupEvents2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.lookup_events2(
    XAmzTargetAwsCloudTrailEventsApi.CLOUD_TRAIL_20131101_LOOKUP_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupEvents2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudTrailEventsApiOrStr](amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_events_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [LookupEvents2ErrorBody](amazon_cloudtrail/errors/lookup_events2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[LookupEvents2ErrorBody](amazon_cloudtrail/errors/lookup_events2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_audit_events(channel_arn: str, *, external_id: str | None = None, body: PutAuditEventsRequest | PutAuditEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutAuditEventsResponse, PutAuditEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Ingests your application events into CloudTrail Lake. A required parameter, auditEvents, accepts the JSON records (also called payload) of events that you want CloudTrail to ingest. You can add up to 100 of these events (or up to 1 MB) per PutAuditEvents request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_audit_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutAuditEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAuditEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_audit_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutAuditEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAuditEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>channel_arn</code> | <code>str</code> | The ARN or ID (the ARN suffix) of a channel. |
| <code>external_id</code> | <code>str \| None</code> | A unique identifier that is conditionally required when the channel's resource policy includes an external ID. This value can be any string, such as a passphrase or account number.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[PutAuditEventsRequest](amazon_cloudtrail/models/put_audit_events_request.py) \| [PutAuditEventsRequestDict](amazon_cloudtrail/models/put_audit_events_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;[PutAuditEventsResponse](amazon_cloudtrail/models/put_audit_events_response.py), [PutAuditEventsErrorBody](amazon_cloudtrail/errors/put_audit_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutAuditEventsResponse](amazon_cloudtrail/models/put_audit_events_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutAuditEventsErrorBody](amazon_cloudtrail/errors/put_audit_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ChannelInsufficientPermission](amazon_cloudtrail/models/channel_insufficient_permission.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_event_configuration(x_amz_target: XAmzTargetPutEventConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutEventConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the event configuration settings for the specified event data store or trail. This operation supports updating the maximum event size, adding or modifying context key selectors for event data store, and configuring aggregation settings for the trail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_event_configuration(
    XAmzTargetPutEventConfiguration.CLOUD_TRAIL_20131101_PUT_EVENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEventConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_event_configuration(
    XAmzTargetPutEventConfiguration.CLOUD_TRAIL_20131101_PUT_EVENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEventConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutEventConfigurationOrStr](amazon_cloudtrail/models/enums/x_amz_target_put_event_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [PutEventConfigurationErrorBody](amazon_cloudtrail/errors/put_event_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutEventConfigurationErrorBody](amazon_cloudtrail/errors/put_event_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_event_selectors(x_amz_target: XAmzTargetPutEventSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutEventSelectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures event selectors (also referred to as basic event selectors) or advanced event selectors for your trail. You can use either AdvancedEventSelectors or EventSelectors, but not both. If you apply AdvancedEventSelectors to a trail, any existing EventSelectors are overwritten. You can use AdvancedEventSelectors to log management events, data events for all resource types, and network activity events. You can use EventSelectors to log management events and data events for the following resource types: AWS::DynamoDB::Table AWS::Lambda::Function AWS::S3::Object You can't use EventSelectors to log network activity events. If you want your trail to log Insights events, be sure the event selector or advanced event selector enables logging of the Insights event types you want configured for your trail. For more information about logging Insights events, see Working with CloudTrail Insights in the CloudTrail User Guide. By default, trails created without specific event selectors are configured to log all read and write management events, and no data events or network activity events. When an event occurs in your account, CloudTrail evaluates the event selectors or advanced event selec

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_event_selectors(
    XAmzTargetPutEventSelectors.CLOUD_TRAIL_20131101_PUT_EVENT_SELECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEventSelectorsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_event_selectors(
    XAmzTargetPutEventSelectors.CLOUD_TRAIL_20131101_PUT_EVENT_SELECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEventSelectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutEventSelectorsOrStr](amazon_cloudtrail/models/enums/x_amz_target_put_event_selectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [PutEventSelectorsErrorBody](amazon_cloudtrail/errors/put_event_selectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutEventSelectorsErrorBody](amazon_cloudtrail/errors/put_event_selectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_insight_selectors(x_amz_target: XAmzTargetPutInsightSelectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutInsightSelectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lets you enable Insights event logging on specific event categories by specifying the Insights selectors that you want to enable on an existing trail or event data store. You also use PutInsightSelectors to turn off Insights event logging, by passing an empty list of Insights types. The valid Insights event types are ApiErrorRateInsight and ApiCallRateInsight, and valid EventCategories are Management and Data. Insights on data events are not supported on event data stores. For event data stores, you can only enable Insights on management events. To enable Insights on an event data store, you must specify the ARNs (or ID suffix of the ARNs) for the source event data store (EventDataStore) and the destination event data store (InsightsDestination). The source event data store logs management events and enables Insights. The destination event data store logs Insights events based upon the management event activity of the source event data store. The source and destination event data stores must belong to the same Amazon Web Services account. To log Insights events for a trail, you must specify the name (TrailName) of the CloudTrail trail for which you want to change or add Insights se

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_insight_selectors(
    XAmzTargetPutInsightSelectors.CLOUD_TRAIL_20131101_PUT_INSIGHT_SELECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutInsightSelectorsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_insight_selectors(
    XAmzTargetPutInsightSelectors.CLOUD_TRAIL_20131101_PUT_INSIGHT_SELECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutInsightSelectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutInsightSelectorsOrStr](amazon_cloudtrail/models/enums/x_amz_target_put_insight_selectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [PutInsightSelectorsErrorBody](amazon_cloudtrail/errors/put_insight_selectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutInsightSelectorsErrorBody](amazon_cloudtrail/errors/put_insight_selectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_organization_delegated_admin(x_amz_target: XAmzTargetRegisterOrganizationDelegatedAdminOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterOrganizationDelegatedAdminErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers an organization’s member account as the CloudTrail delegated administrator.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.register_organization_delegated_admin(
    XAmzTargetRegisterOrganizationDelegatedAdmin.CLOUD_TRAIL_20131101_REGISTER_ORGANIZATION_DELEGATED_ADMIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterOrganizationDelegatedAdminErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.register_organization_delegated_admin(
    XAmzTargetRegisterOrganizationDelegatedAdmin.CLOUD_TRAIL_20131101_REGISTER_ORGANIZATION_DELEGATED_ADMIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterOrganizationDelegatedAdminErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterOrganizationDelegatedAdminOrStr](amazon_cloudtrail/models/enums/x_amz_target_register_organization_delegated_admin.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [RegisterOrganizationDelegatedAdminErrorBody](amazon_cloudtrail/errors/register_organization_delegated_admin_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterOrganizationDelegatedAdminErrorBody](amazon_cloudtrail/errors/register_organization_delegated_admin_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_sample_queries(x_amz_target: XAmzTargetSearchSampleQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SearchSampleQueriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Searches sample queries and returns a list of sample queries that are sorted by relevance. To search for sample queries, provide a natural language SearchPhrase in English.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search_sample_queries(
    XAmzTargetSearchSampleQueries.CLOUD_TRAIL_20131101_SEARCH_SAMPLE_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchSampleQueriesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search_sample_queries(
    XAmzTargetSearchSampleQueries.CLOUD_TRAIL_20131101_SEARCH_SAMPLE_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchSampleQueriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSearchSampleQueriesOrStr](amazon_cloudtrail/models/enums/x_amz_target_search_sample_queries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [SearchSampleQueriesErrorBody](amazon_cloudtrail/errors/search_sample_queries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SearchSampleQueriesErrorBody](amazon_cloudtrail/errors/search_sample_queries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_dashboard_refresh(x_amz_target: XAmzTargetStartDashboardRefreshOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartDashboardRefreshErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Starts a refresh of the specified dashboard. Each time a dashboard is refreshed, CloudTrail runs queries to populate the dashboard's widgets. CloudTrail must be granted permissions to run the StartQuery operation on your behalf. To provide permissions, run the PutResourcePolicy operation to attach a resource-based policy to each event data store. For more information, see Example: Allow CloudTrail to run queries to populate a dashboard in the CloudTrail User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_dashboard_refresh(
    XAmzTargetStartDashboardRefresh.CLOUD_TRAIL_20131101_START_DASHBOARD_REFRESH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDashboardRefreshErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_dashboard_refresh(
    XAmzTargetStartDashboardRefresh.CLOUD_TRAIL_20131101_START_DASHBOARD_REFRESH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDashboardRefreshErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartDashboardRefreshOrStr](amazon_cloudtrail/models/enums/x_amz_target_start_dashboard_refresh.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [StartDashboardRefreshErrorBody](amazon_cloudtrail/errors/start_dashboard_refresh_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartDashboardRefreshErrorBody](amazon_cloudtrail/errors/start_dashboard_refresh_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_event_data_store_ingestion(x_amz_target: XAmzTargetStartEventDataStoreIngestionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartEventDataStoreIngestionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Starts the ingestion of live events on an event data store specified as either an ARN or the ID portion of the ARN. To start ingestion, the event data store Status must be STOPPED_INGESTION and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_event_data_store_ingestion(
    XAmzTargetStartEventDataStoreIngestion.CLOUD_TRAIL_20131101_START_EVENT_DATA_STORE_INGESTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartEventDataStoreIngestionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_event_data_store_ingestion(
    XAmzTargetStartEventDataStoreIngestion.CLOUD_TRAIL_20131101_START_EVENT_DATA_STORE_INGESTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartEventDataStoreIngestionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartEventDataStoreIngestionOrStr](amazon_cloudtrail/models/enums/x_amz_target_start_event_data_store_ingestion.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [StartEventDataStoreIngestionErrorBody](amazon_cloudtrail/errors/start_event_data_store_ingestion_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartEventDataStoreIngestionErrorBody](amazon_cloudtrail/errors/start_event_data_store_ingestion_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_logging(x_amz_target: XAmzTargetStartLoggingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartLoggingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the recording of Amazon Web Services API calls and log file delivery for a trail. For a trail that is enabled in all Regions, this operation must be called from the Region in which the trail was created. This operation cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled in all Regions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_logging(XAmzTargetStartLogging.CLOUD_TRAIL_20131101_START_LOGGING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartLoggingErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_logging(
    XAmzTargetStartLogging.CLOUD_TRAIL_20131101_START_LOGGING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartLoggingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartLoggingOrStr](amazon_cloudtrail/models/enums/x_amz_target_start_logging.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [StartLoggingErrorBody](amazon_cloudtrail/errors/start_logging_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartLoggingErrorBody](amazon_cloudtrail/errors/start_logging_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_event_data_store_ingestion(x_amz_target: XAmzTargetStopEventDataStoreIngestionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopEventDataStoreIngestionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Stops the ingestion of live events on an event data store specified as either an ARN or the ID portion of the ARN. To stop ingestion, the event data store Status must be ENABLED and the eventCategory must be Management, Data, NetworkActivity, or ConfigurationItem.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_event_data_store_ingestion(
    XAmzTargetStopEventDataStoreIngestion.CLOUD_TRAIL_20131101_STOP_EVENT_DATA_STORE_INGESTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopEventDataStoreIngestionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_event_data_store_ingestion(
    XAmzTargetStopEventDataStoreIngestion.CLOUD_TRAIL_20131101_STOP_EVENT_DATA_STORE_INGESTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopEventDataStoreIngestionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopEventDataStoreIngestionOrStr](amazon_cloudtrail/models/enums/x_amz_target_stop_event_data_store_ingestion.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [StopEventDataStoreIngestionErrorBody](amazon_cloudtrail/errors/stop_event_data_store_ingestion_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopEventDataStoreIngestionErrorBody](amazon_cloudtrail/errors/stop_event_data_store_ingestion_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_logging(x_amz_target: XAmzTargetStopLoggingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopLoggingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Suspends the recording of Amazon Web Services API calls and log file delivery for the specified trail. Under most circumstances, there is no need to use this action. You can update a trail without stopping it first. This action is the only way to stop recording. For a trail enabled in all Regions, this operation must be called from the Region in which the trail was created, or an InvalidHomeRegionException will occur. This operation cannot be called on the shadow trails (replicated trails in other Regions) of a trail enabled in all Regions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_logging(XAmzTargetStopLogging.CLOUD_TRAIL_20131101_STOP_LOGGING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopLoggingErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_logging(
    XAmzTargetStopLogging.CLOUD_TRAIL_20131101_STOP_LOGGING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopLoggingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopLoggingOrStr](amazon_cloudtrail/models/enums/x_amz_target_stop_logging.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [StopLoggingErrorBody](amazon_cloudtrail/errors/stop_logging_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopLoggingErrorBody](amazon_cloudtrail/errors/stop_logging_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## QueryApi

> Source: [QueryApi](amazon_cloudtrail/apis/query_api.py)

<details>
<summary><code>def cancel_query(x_amz_target: XAmzTargetAwsCloudTrailQueryApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Cancels a query if the query is not in a terminated state, such as CANCELLED, FAILED, TIMED_OUT, or FINISHED. You must specify an ARN value for EventDataStore. The ID of the query that you want to cancel is also required. When you run CancelQuery, the query status might show as CANCELLED even if the operation is not yet finished.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_api.with_raw_response.cancel_query(
    XAmzTargetAwsCloudTrailQueryApi.CLOUD_TRAIL_20131101_CANCEL_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelQueryErrorBody
```

**Async**

```python
result = await async_client.query_api.with_raw_response.cancel_query(
    XAmzTargetAwsCloudTrailQueryApi.CLOUD_TRAIL_20131101_CANCEL_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudTrailQueryApiOrStr](amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_query_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [CancelQueryErrorBody](amazon_cloudtrail/errors/cancel_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelQueryErrorBody](amazon_cloudtrail/errors/cancel_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_query(x_amz_target: XAmzTargetDescribeQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns metadata about a query, including query run time in milliseconds, number of events scanned and matched, and query status. If the query results were delivered to an S3 bucket, the response also provides the S3 URI and the delivery status. You must specify either QueryId or QueryAlias. Specifying the QueryAlias parameter returns information about the last query run for the alias. You can provide RefreshId along with QueryAlias to view the query results of a dashboard query for the specified RefreshId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_api.with_raw_response.describe_query(XAmzTargetDescribeQuery.CLOUD_TRAIL_20131101_DESCRIBE_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQueryErrorBody
```

**Async**

```python
result = await async_client.query_api.with_raw_response.describe_query(
    XAmzTargetDescribeQuery.CLOUD_TRAIL_20131101_DESCRIBE_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeQueryOrStr](amazon_cloudtrail/models/enums/x_amz_target_describe_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [DescribeQueryErrorBody](amazon_cloudtrail/errors/describe_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeQueryErrorBody](amazon_cloudtrail/errors/describe_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_query(x_amz_target: XAmzTargetGenerateQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Generates a query from a natural language prompt. This operation uses generative artificial intelligence (generative AI) to produce a ready-to-use SQL query from the prompt. The prompt can be a question or a statement about the event data in your event data store. For example, you can enter prompts like "What are my top errors in the past month?" and “Give me a list of users that used SNS.” The prompt must be in English. For information about limitations, permissions, and supported Regions, see Create CloudTrail Lake queries from natural language prompts in the CloudTrail user guide. Do not include any personally identifying, confidential, or sensitive information in your prompts. This feature uses generative AI large language models (LLMs); we recommend double-checking the LLM response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_api.with_raw_response.generate_query(XAmzTargetGenerateQuery.CLOUD_TRAIL_20131101_GENERATE_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateQueryErrorBody
```

**Async**

```python
result = await async_client.query_api.with_raw_response.generate_query(
    XAmzTargetGenerateQuery.CLOUD_TRAIL_20131101_GENERATE_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGenerateQueryOrStr](amazon_cloudtrail/models/enums/x_amz_target_generate_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GenerateQueryErrorBody](amazon_cloudtrail/errors/generate_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateQueryErrorBody](amazon_cloudtrail/errors/generate_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_queries(x_amz_target: XAmzTargetListQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListQueriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Returns a list of queries and query statuses for the past seven days. You must specify an ARN value for EventDataStore. Optionally, to shorten the list of results, you can specify a time range, formatted as timestamps, by adding StartTime and EndTime parameters, and a QueryStatus value. Valid values for QueryStatus include QUEUED, RUNNING, FINISHED, FAILED, TIMED_OUT, or CANCELLED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_api.with_raw_response.list_queries(XAmzTargetListQueries.CLOUD_TRAIL_20131101_LIST_QUERIES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListQueriesErrorBody
```

**Async**

```python
result = await async_client.query_api.with_raw_response.list_queries(
    XAmzTargetListQueries.CLOUD_TRAIL_20131101_LIST_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListQueriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListQueriesOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_queries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListQueriesErrorBody](amazon_cloudtrail/errors/list_queries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListQueriesErrorBody](amazon_cloudtrail/errors/list_queries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_query(x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CloudTrail Lake will no longer be open to new customers starting May 31, 2026. If you would like to use CloudTrail Lake, sign up prior to that date. Existing customers can continue to use the service as normal. For more information, see CloudTrail Lake availability change. Starts a CloudTrail Lake query. Use the QueryStatement parameter to provide your SQL query, enclosed in single quotation marks. Use the optional DeliveryS3Uri parameter to deliver the query results to an S3 bucket. StartQuery requires you specify either the QueryStatement parameter, or a QueryAlias and any QueryParameters. In the current release, the QueryAlias and QueryParameters parameters are used only for the queries that populate the CloudTrail Lake dashboards.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_api.with_raw_response.start_query(XAmzTargetStartQuery.CLOUD_TRAIL_20131101_START_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryErrorBody
```

**Async**

```python
result = await async_client.query_api.with_raw_response.start_query(
    XAmzTargetStartQuery.CLOUD_TRAIL_20131101_START_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartQueryOrStr](amazon_cloudtrail/models/enums/x_amz_target_start_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [StartQueryErrorBody](amazon_cloudtrail/errors/start_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartQueryErrorBody](amazon_cloudtrail/errors/start_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourcePolicy

> Source: [ResourcePolicy](amazon_cloudtrail/apis/resource_policy.py)

<details>
<summary><code>def delete_resource_policy(x_amz_target: XAmzTargetAwsCloudTrailResourcePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the resource-based policy attached to the CloudTrail event data store, dashboard, or channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policy.with_raw_response.delete_resource_policy(
    XAmzTargetAwsCloudTrailResourcePolicyApi.CLOUD_TRAIL_20131101_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policy.with_raw_response.delete_resource_policy(
    XAmzTargetAwsCloudTrailResourcePolicyApi.CLOUD_TRAIL_20131101_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudTrailResourcePolicyApiOrStr](amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_resource_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [DeleteResourcePolicyErrorBody](amazon_cloudtrail/errors/delete_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourcePolicyErrorBody](amazon_cloudtrail/errors/delete_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_policy(x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the JSON text of the resource-based policy document attached to the CloudTrail event data store, dashboard, or channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policy.with_raw_response.get_resource_policy(
    XAmzTargetGetResourcePolicy.CLOUD_TRAIL_20131101_GET_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policy.with_raw_response.get_resource_policy(
    XAmzTargetGetResourcePolicy.CLOUD_TRAIL_20131101_GET_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResourcePolicyOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetResourcePolicyErrorBody](amazon_cloudtrail/errors/get_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourcePolicyErrorBody](amazon_cloudtrail/errors/get_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_policy(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a resource-based permission policy to a CloudTrail event data store, dashboard, or channel. For more information about resource-based policies, see CloudTrail resource-based policy examples in the CloudTrail User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policy.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.CLOUD_TRAIL_20131101_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policy.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.CLOUD_TRAIL_20131101_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutResourcePolicyOrStr](amazon_cloudtrail/models/enums/x_amz_target_put_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [PutResourcePolicyErrorBody](amazon_cloudtrail/errors/put_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutResourcePolicyErrorBody](amazon_cloudtrail/errors/put_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TagApi

> Source: [TagApi](amazon_cloudtrail/apis/tag_api.py)

<details>
<summary><code>def add_tags(x_amz_target: XAmzTargetAwsCloudTrailTagApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to a trail, event data store, dashboard, or channel, up to a limit of 50. Overwrites an existing tag's value when a new value is specified for an existing tag key. Tag key names must be unique; you cannot have two keys with the same name but different values. If you specify a key without a value, the tag will be created with the specified key and a value of null. You can tag a trail or event data store that applies to all Amazon Web Services Regions only from the Region in which the trail or event data store was created (also known as its home Region).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.add_tags(XAmzTargetAwsCloudTrailTagApi.CLOUD_TRAIL_20131101_ADD_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.add_tags(
    XAmzTargetAwsCloudTrailTagApi.CLOUD_TRAIL_20131101_ADD_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudTrailTagApiOrStr](amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_tag_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [AddTagsErrorBody](amazon_cloudtrail/errors/add_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTagsErrorBody](amazon_cloudtrail/errors/add_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags(x_amz_target: XAmzTargetListTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags for the specified trails, event data stores, dashboards, or channels in the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.list_tags(XAmzTargetListTags.CLOUD_TRAIL_20131101_LIST_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.list_tags(XAmzTargetListTags.CLOUD_TRAIL_20131101_LIST_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListTagsErrorBody](amazon_cloudtrail/errors/list_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsErrorBody](amazon_cloudtrail/errors/list_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags(x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from a trail, event data store, dashboard, or channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.remove_tags(XAmzTargetRemoveTags.CLOUD_TRAIL_20131101_REMOVE_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.remove_tags(XAmzTargetRemoveTags.CLOUD_TRAIL_20131101_REMOVE_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveTagsOrStr](amazon_cloudtrail/models/enums/x_amz_target_remove_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [RemoveTagsErrorBody](amazon_cloudtrail/errors/remove_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTagsErrorBody](amazon_cloudtrail/errors/remove_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Trails

> Source: [Trails](amazon_cloudtrail/apis/trails.py)

<details>
<summary><code>def create_trail(x_amz_target: XAmzTargetAwsCloudTrailTrailsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTrailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a trail that specifies the settings for delivery of log data to an Amazon S3 bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trails.with_raw_response.create_trail(
    XAmzTargetAwsCloudTrailTrailsApi.CLOUD_TRAIL_20131101_CREATE_TRAIL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrailErrorBody
```

**Async**

```python
result = await async_client.trails.with_raw_response.create_trail(
    XAmzTargetAwsCloudTrailTrailsApi.CLOUD_TRAIL_20131101_CREATE_TRAIL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudTrailTrailsApiOrStr](amazon_cloudtrail/models/enums/x_amz_target_aws_cloud_trail_trails_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [CreateTrailErrorBody](amazon_cloudtrail/errors/create_trail_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTrailErrorBody](amazon_cloudtrail/errors/create_trail_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_trail(x_amz_target: XAmzTargetDeleteTrailOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTrailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a trail. This operation must be called from the Region in which the trail was created. DeleteTrail cannot be called on the shadow trails (replicated trails in other Regions) of a trail that is enabled in all Regions. While deleting a CloudTrail trail is an irreversible action, CloudTrail does not delete log files in the Amazon S3 bucket for that trail, the Amazon S3 bucket itself, or the CloudWatchlog group to which the trail delivers events. Deleting a multi-Region trail will stop logging of events in all Amazon Web Services Regions enabled in your Amazon Web Services account. Deleting a single-Region trail will stop logging of events in that Region only. It will not stop logging of events in other Regions even if the trails in those other Regions have identical names to the deleted trail. For information about account closure and deletion of CloudTrail trails, see https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-account-closure.html.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trails.with_raw_response.delete_trail(XAmzTargetDeleteTrail.CLOUD_TRAIL_20131101_DELETE_TRAIL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrailErrorBody
```

**Async**

```python
result = await async_client.trails.with_raw_response.delete_trail(
    XAmzTargetDeleteTrail.CLOUD_TRAIL_20131101_DELETE_TRAIL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTrailOrStr](amazon_cloudtrail/models/enums/x_amz_target_delete_trail.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [DeleteTrailErrorBody](amazon_cloudtrail/errors/delete_trail_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTrailErrorBody](amazon_cloudtrail/errors/delete_trail_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_trails(x_amz_target: XAmzTargetDescribeTrailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTrailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves settings for one or more trails associated with the current Region for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trails.with_raw_response.describe_trails(XAmzTargetDescribeTrails.CLOUD_TRAIL_20131101_DESCRIBE_TRAILS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrailsErrorBody
```

**Async**

```python
result = await async_client.trails.with_raw_response.describe_trails(
    XAmzTargetDescribeTrails.CLOUD_TRAIL_20131101_DESCRIBE_TRAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTrailsOrStr](amazon_cloudtrail/models/enums/x_amz_target_describe_trails.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [DescribeTrailsErrorBody](amazon_cloudtrail/errors/describe_trails_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTrailsErrorBody](amazon_cloudtrail/errors/describe_trails_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trail(x_amz_target: XAmzTargetGetTrailOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTrailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns settings information for a specified trail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trails.with_raw_response.get_trail(XAmzTargetGetTrail.CLOUD_TRAIL_20131101_GET_TRAIL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrailErrorBody
```

**Async**

```python
result = await async_client.trails.with_raw_response.get_trail(XAmzTargetGetTrail.CLOUD_TRAIL_20131101_GET_TRAIL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTrailOrStr](amazon_cloudtrail/models/enums/x_amz_target_get_trail.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [GetTrailErrorBody](amazon_cloudtrail/errors/get_trail_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTrailErrorBody](amazon_cloudtrail/errors/get_trail_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_trails(x_amz_target: XAmzTargetListTrailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTrailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists trails that are in the current account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trails.with_raw_response.list_trails(XAmzTargetListTrails.CLOUD_TRAIL_20131101_LIST_TRAILS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrailsErrorBody
```

**Async**

```python
result = await async_client.trails.with_raw_response.list_trails(XAmzTargetListTrails.CLOUD_TRAIL_20131101_LIST_TRAILS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTrailsOrStr](amazon_cloudtrail/models/enums/x_amz_target_list_trails.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [ListTrailsErrorBody](amazon_cloudtrail/errors/list_trails_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTrailsErrorBody](amazon_cloudtrail/errors/list_trails_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_trail(x_amz_target: XAmzTargetUpdateTrailOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTrailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates trail settings that control what events you are logging, and how to handle log files. Changes to a trail do not require stopping the CloudTrail service. Use this action to designate an existing bucket for log delivery. If the existing bucket has previously been a target for CloudTrail log files, an IAM policy exists for the bucket. UpdateTrail must be called from the Region in which the trail was created; otherwise, an InvalidHomeRegionException is thrown.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trails.with_raw_response.update_trail(XAmzTargetUpdateTrail.CLOUD_TRAIL_20131101_UPDATE_TRAIL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrailErrorBody
```

**Async**

```python
result = await async_client.trails.with_raw_response.update_trail(
    XAmzTargetUpdateTrail.CLOUD_TRAIL_20131101_UPDATE_TRAIL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTrailOrStr](amazon_cloudtrail/models/enums/x_amz_target_update_trail.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudtrail/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudtrail/core/results.py)&#91;None, [UpdateTrailErrorBody](amazon_cloudtrail/errors/update_trail_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTrailErrorBody](amazon_cloudtrail/errors/update_trail_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429 | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudtrail/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

