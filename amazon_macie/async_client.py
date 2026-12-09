from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.admin import AsyncAdmin
from .apis.administrator import AsyncAdministrator
from .apis.allow_lists import AsyncAllowLists
from .apis.automated_discovery import AsyncAutomatedDiscovery
from .apis.classification_export_configuration_api import AsyncClassificationExportConfigurationApi
from .apis.classification_scopes import AsyncClassificationScopes
from .apis.custom_data_identifiers_api import AsyncCustomDataIdentifiersApi
from .apis.data_sources import AsyncDataSources
from .apis.findings import AsyncFindings
from .apis.findings_publication_configuration import AsyncFindingsPublicationConfiguration
from .apis.findingsfilters import AsyncFindingsfilters
from .apis.invitations import AsyncInvitations
from .apis.jobs import AsyncJobs
from .apis.macie import AsyncMacie
from .apis.managed_data_identifiers import AsyncManagedDataIdentifiers
from .apis.master import AsyncMaster
from .apis.members import AsyncMembers
from .apis.resource_profiles import AsyncResourceProfiles
from .apis.reveal_configuration_api import AsyncRevealConfigurationApi
from .apis.tags import AsyncTags
from .apis.templates import AsyncTemplates
from .apis.usage import AsyncUsage
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonMacieClient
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


class AsyncAmazonMacieClient(BaseAmazonMacieClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonMacieClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_MACIE_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def admin(self) -> AsyncAdmin:
        return AsyncAdmin(self._raw_client, self._server, self._auth)

    @cached_property
    def administrator(self) -> AsyncAdministrator:
        return AsyncAdministrator(self._raw_client, self._server, self._auth)

    @cached_property
    def allow_lists(self) -> AsyncAllowLists:
        return AsyncAllowLists(self._raw_client, self._server, self._auth)

    @cached_property
    def automated_discovery(self) -> AsyncAutomatedDiscovery:
        return AsyncAutomatedDiscovery(self._raw_client, self._server, self._auth)

    @cached_property
    def classification_export_configuration_api(self) -> AsyncClassificationExportConfigurationApi:
        return AsyncClassificationExportConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def classification_scopes(self) -> AsyncClassificationScopes:
        return AsyncClassificationScopes(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data_identifiers_api(self) -> AsyncCustomDataIdentifiersApi:
        return AsyncCustomDataIdentifiersApi(self._raw_client, self._server, self._auth)

    @cached_property
    def data_sources(self) -> AsyncDataSources:
        return AsyncDataSources(self._raw_client, self._server, self._auth)

    @cached_property
    def findings(self) -> AsyncFindings:
        return AsyncFindings(self._raw_client, self._server, self._auth)

    @cached_property
    def findings_publication_configuration(self) -> AsyncFindingsPublicationConfiguration:
        return AsyncFindingsPublicationConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def findingsfilters(self) -> AsyncFindingsfilters:
        return AsyncFindingsfilters(self._raw_client, self._server, self._auth)

    @cached_property
    def invitations(self) -> AsyncInvitations:
        return AsyncInvitations(self._raw_client, self._server, self._auth)

    @cached_property
    def jobs(self) -> AsyncJobs:
        return AsyncJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def macie(self) -> AsyncMacie:
        return AsyncMacie(self._raw_client, self._server, self._auth)

    @cached_property
    def managed_data_identifiers(self) -> AsyncManagedDataIdentifiers:
        return AsyncManagedDataIdentifiers(self._raw_client, self._server, self._auth)

    @cached_property
    def master(self) -> AsyncMaster:
        return AsyncMaster(self._raw_client, self._server, self._auth)

    @cached_property
    def members(self) -> AsyncMembers:
        return AsyncMembers(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_profiles(self) -> AsyncResourceProfiles:
        return AsyncResourceProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def reveal_configuration_api(self) -> AsyncRevealConfigurationApi:
        return AsyncRevealConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def templates(self) -> AsyncTemplates:
        return AsyncTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def usage(self) -> AsyncUsage:
        return AsyncUsage(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonMacieClient
