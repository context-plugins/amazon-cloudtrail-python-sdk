from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.channel_api import AsyncChannelApi
from .apis.dashboard import AsyncDashboard
from .apis.event_data_stores import AsyncEventDataStores
from .apis.events import AsyncEvents
from .apis.import_api import AsyncImportApi
from .apis.operations import AsyncOperations
from .apis.query_api import AsyncQueryApi
from .apis.resource_policy import AsyncResourcePolicy
from .apis.tag_api import AsyncTagApi
from .apis.trails import AsyncTrails
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCloudtrailClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonCloudtrailClient(BaseAmazonCloudtrailClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonCloudtrailClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_CLOUDTRAIL_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def channel_api(self) -> AsyncChannelApi:
        return AsyncChannelApi(self._raw_client, self._server, self._auth)

    @cached_property
    def dashboard(self) -> AsyncDashboard:
        return AsyncDashboard(self._raw_client, self._server, self._auth)

    @cached_property
    def event_data_stores(self) -> AsyncEventDataStores:
        return AsyncEventDataStores(self._raw_client, self._server, self._auth)

    @cached_property
    def events(self) -> AsyncEvents:
        return AsyncEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def import_api(self) -> AsyncImportApi:
        return AsyncImportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def query_api(self) -> AsyncQueryApi:
        return AsyncQueryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_policy(self) -> AsyncResourcePolicy:
        return AsyncResourcePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_api(self) -> AsyncTagApi:
        return AsyncTagApi(self._raw_client, self._server, self._auth)

    @cached_property
    def trails(self) -> AsyncTrails:
        return AsyncTrails(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonCloudtrailClient
