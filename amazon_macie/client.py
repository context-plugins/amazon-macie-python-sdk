from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.admin import Admin
from .apis.administrator import Administrator
from .apis.allow_lists import AllowLists
from .apis.automated_discovery import AutomatedDiscovery
from .apis.classification_export_configuration_api import ClassificationExportConfigurationApi
from .apis.classification_scopes import ClassificationScopes
from .apis.custom_data_identifiers_api import CustomDataIdentifiersApi
from .apis.data_sources import DataSources
from .apis.findings import Findings
from .apis.findings_publication_configuration import FindingsPublicationConfiguration
from .apis.findingsfilters import Findingsfilters
from .apis.invitations import Invitations
from .apis.jobs import Jobs
from .apis.macie import Macie
from .apis.managed_data_identifiers import ManagedDataIdentifiers
from .apis.master import Master
from .apis.members import Members
from .apis.resource_profiles import ResourceProfiles
from .apis.reveal_configuration_api import RevealConfigurationApi
from .apis.tags import Tags
from .apis.templates import Templates
from .apis.usage import Usage
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonMacieClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonMacieClient(BaseAmazonMacieClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def admin(self) -> Admin:
        return Admin(self._raw_client, self._server, self._auth)

    @cached_property
    def administrator(self) -> Administrator:
        return Administrator(self._raw_client, self._server, self._auth)

    @cached_property
    def allow_lists(self) -> AllowLists:
        return AllowLists(self._raw_client, self._server, self._auth)

    @cached_property
    def automated_discovery(self) -> AutomatedDiscovery:
        return AutomatedDiscovery(self._raw_client, self._server, self._auth)

    @cached_property
    def classification_export_configuration_api(self) -> ClassificationExportConfigurationApi:
        return ClassificationExportConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def classification_scopes(self) -> ClassificationScopes:
        return ClassificationScopes(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data_identifiers_api(self) -> CustomDataIdentifiersApi:
        return CustomDataIdentifiersApi(self._raw_client, self._server, self._auth)

    @cached_property
    def data_sources(self) -> DataSources:
        return DataSources(self._raw_client, self._server, self._auth)

    @cached_property
    def findings(self) -> Findings:
        return Findings(self._raw_client, self._server, self._auth)

    @cached_property
    def findings_publication_configuration(self) -> FindingsPublicationConfiguration:
        return FindingsPublicationConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def findingsfilters(self) -> Findingsfilters:
        return Findingsfilters(self._raw_client, self._server, self._auth)

    @cached_property
    def invitations(self) -> Invitations:
        return Invitations(self._raw_client, self._server, self._auth)

    @cached_property
    def jobs(self) -> Jobs:
        return Jobs(self._raw_client, self._server, self._auth)

    @cached_property
    def macie(self) -> Macie:
        return Macie(self._raw_client, self._server, self._auth)

    @cached_property
    def managed_data_identifiers(self) -> ManagedDataIdentifiers:
        return ManagedDataIdentifiers(self._raw_client, self._server, self._auth)

    @cached_property
    def master(self) -> Master:
        return Master(self._raw_client, self._server, self._auth)

    @cached_property
    def members(self) -> Members:
        return Members(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_profiles(self) -> ResourceProfiles:
        return ResourceProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def reveal_configuration_api(self) -> RevealConfigurationApi:
        return RevealConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def templates(self) -> Templates:
        return Templates(self._raw_client, self._server, self._auth)

    @cached_property
    def usage(self) -> Usage:
        return Usage(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonMacieClient
