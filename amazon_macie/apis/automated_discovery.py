from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.batch_update_automated_discovery_accounts_error import (
    BatchUpdateAutomatedDiscoveryAccountsErrorBody,
    batch_update_automated_discovery_accounts_error_mapper,
)
from ..errors.get_automated_discovery_configuration_error import (
    GetAutomatedDiscoveryConfigurationErrorBody,
    get_automated_discovery_configuration_error_mapper,
)
from ..errors.list_automated_discovery_accounts_error import (
    ListAutomatedDiscoveryAccountsErrorBody,
    list_automated_discovery_accounts_error_mapper,
)
from ..errors.update_automated_discovery_configuration_error import (
    UpdateAutomatedDiscoveryConfigurationErrorBody,
    update_automated_discovery_configuration_error_mapper,
)
from ..models.automated_discovery_accounts_request import (
    AutomatedDiscoveryAccountsRequest,
    AutomatedDiscoveryAccountsRequestDict,
)
from ..models.automated_discovery_configuration_request import (
    AutomatedDiscoveryConfigurationRequest,
    AutomatedDiscoveryConfigurationRequestDict,
)
from ..models.batch_update_automated_discovery_accounts_response import BatchUpdateAutomatedDiscoveryAccountsResponse
from ..models.get_automated_discovery_configuration_response import GetAutomatedDiscoveryConfigurationResponse
from ..models.list_automated_discovery_accounts_response import ListAutomatedDiscoveryAccountsResponse
from ..server.server import Server


class AutomatedDiscovery:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AutomatedDiscoveryWithRawResponse(client, server, auth)

    def batch_update_automated_discovery_accounts(
        self,
        *,
        body: AutomatedDiscoveryAccountsRequest | AutomatedDiscoveryAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchUpdateAutomatedDiscoveryAccountsResponse:
        """Changes the status of automated sensitive data discovery for one or more accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_update_automated_discovery_accounts(
                body=body, request_options=request_options
            ),
        )

    def get_automated_discovery_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAutomatedDiscoveryConfigurationResponse:
        """Retrieves the configuration settings and status of automated sensitive data discovery for an organization or
        standalone account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_automated_discovery_configuration(request_options=request_options))

    def list_automated_discovery_accounts(
        self,
        *,
        account_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAutomatedDiscoveryAccountsResponse:
        """Retrieves the status of automated sensitive data discovery for one or more accounts.

        Args:
            account_ids: The Amazon Web Services account ID for each account, for as many as 50 accounts. To retrieve
                the status for multiple accounts, append the accountIds parameter and argument for each account,
                separated by an ampersand (&amp;). To retrieve the status for all the accounts in an organization, omit
                this parameter.
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_automated_discovery_accounts(
                account_ids=account_ids, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_automated_discovery_configuration(
        self,
        *,
        body: AutomatedDiscoveryConfigurationRequest | AutomatedDiscoveryConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Changes the configuration settings and status of automated sensitive data discovery for an organization or
        standalone account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_automated_discovery_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AutomatedDiscoveryWithRawResponse:
        return self._with_raw_response


class AsyncAutomatedDiscovery:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAutomatedDiscoveryWithRawResponse(client, server, auth)

    async def batch_update_automated_discovery_accounts(
        self,
        *,
        body: AutomatedDiscoveryAccountsRequest | AutomatedDiscoveryAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchUpdateAutomatedDiscoveryAccountsResponse:
        """Changes the status of automated sensitive data discovery for one or more accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_update_automated_discovery_accounts(
                body=body, request_options=request_options
            ),
        )

    async def get_automated_discovery_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAutomatedDiscoveryConfigurationResponse:
        """Retrieves the configuration settings and status of automated sensitive data discovery for an organization or
        standalone account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_automated_discovery_configuration(request_options=request_options)
        )

    async def list_automated_discovery_accounts(
        self,
        *,
        account_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAutomatedDiscoveryAccountsResponse:
        """Retrieves the status of automated sensitive data discovery for one or more accounts.

        Args:
            account_ids: The Amazon Web Services account ID for each account, for as many as 50 accounts. To retrieve
                the status for multiple accounts, append the accountIds parameter and argument for each account,
                separated by an ampersand (&amp;). To retrieve the status for all the accounts in an organization, omit
                this parameter.
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_automated_discovery_accounts(
                account_ids=account_ids, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_automated_discovery_configuration(
        self,
        *,
        body: AutomatedDiscoveryConfigurationRequest | AutomatedDiscoveryConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Changes the configuration settings and status of automated sensitive data discovery for an organization or
        standalone account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_automated_discovery_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAutomatedDiscoveryWithRawResponse:
        return self._with_raw_response


class AutomatedDiscoveryWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_update_automated_discovery_accounts(
        self,
        *,
        body: AutomatedDiscoveryAccountsRequest | AutomatedDiscoveryAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateAutomatedDiscoveryAccountsResponse, BatchUpdateAutomatedDiscoveryAccountsErrorBody]:
        """Changes the status of automated sensitive data discovery for one or more accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/automated-discovery/accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AutomatedDiscoveryAccountsRequest | AutomatedDiscoveryAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchUpdateAutomatedDiscoveryAccountsResponse],
            error_mapper=batch_update_automated_discovery_accounts_error_mapper,
            request_options=request_options,
        )

    def get_automated_discovery_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedDiscoveryConfigurationResponse, GetAutomatedDiscoveryConfigurationErrorBody]:
        """Retrieves the configuration settings and status of automated sensitive data discovery for an organization or
        standalone account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automated-discovery/configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAutomatedDiscoveryConfigurationResponse],
            error_mapper=get_automated_discovery_configuration_error_mapper,
            request_options=request_options,
        )

    def list_automated_discovery_accounts(
        self,
        *,
        account_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAutomatedDiscoveryAccountsResponse, ListAutomatedDiscoveryAccountsErrorBody]:
        """Retrieves the status of automated sensitive data discovery for one or more accounts.

        Args:
            account_ids: The Amazon Web Services account ID for each account, for as many as 50 accounts. To retrieve
                the status for multiple accounts, append the accountIds parameter and argument for each account,
                separated by an ampersand (&amp;). To retrieve the status for all the accounts in an organization, omit
                this parameter.
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automated-discovery/accounts"),
            query_params=[
                param[list[str] | None]("accountIds", account_ids),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAutomatedDiscoveryAccountsResponse],
            error_mapper=list_automated_discovery_accounts_error_mapper,
            request_options=request_options,
        )

    def update_automated_discovery_configuration(
        self,
        *,
        body: AutomatedDiscoveryConfigurationRequest | AutomatedDiscoveryConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAutomatedDiscoveryConfigurationErrorBody]:
        """Changes the configuration settings and status of automated sensitive data discovery for an organization or
        standalone account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/automated-discovery/configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AutomatedDiscoveryConfigurationRequest | AutomatedDiscoveryConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_automated_discovery_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncAutomatedDiscoveryWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_update_automated_discovery_accounts(
        self,
        *,
        body: AutomatedDiscoveryAccountsRequest | AutomatedDiscoveryAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateAutomatedDiscoveryAccountsResponse, BatchUpdateAutomatedDiscoveryAccountsErrorBody]:
        """Changes the status of automated sensitive data discovery for one or more accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/automated-discovery/accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AutomatedDiscoveryAccountsRequest | AutomatedDiscoveryAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchUpdateAutomatedDiscoveryAccountsResponse],
            error_mapper=batch_update_automated_discovery_accounts_error_mapper,
            request_options=request_options,
        )

    async def get_automated_discovery_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedDiscoveryConfigurationResponse, GetAutomatedDiscoveryConfigurationErrorBody]:
        """Retrieves the configuration settings and status of automated sensitive data discovery for an organization or
        standalone account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automated-discovery/configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAutomatedDiscoveryConfigurationResponse],
            error_mapper=get_automated_discovery_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_automated_discovery_accounts(
        self,
        *,
        account_ids: list[str] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAutomatedDiscoveryAccountsResponse, ListAutomatedDiscoveryAccountsErrorBody]:
        """Retrieves the status of automated sensitive data discovery for one or more accounts.

        Args:
            account_ids: The Amazon Web Services account ID for each account, for as many as 50 accounts. To retrieve
                the status for multiple accounts, append the accountIds parameter and argument for each account,
                separated by an ampersand (&amp;). To retrieve the status for all the accounts in an organization, omit
                this parameter.
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automated-discovery/accounts"),
            query_params=[
                param[list[str] | None]("accountIds", account_ids),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAutomatedDiscoveryAccountsResponse],
            error_mapper=list_automated_discovery_accounts_error_mapper,
            request_options=request_options,
        )

    async def update_automated_discovery_configuration(
        self,
        *,
        body: AutomatedDiscoveryConfigurationRequest | AutomatedDiscoveryConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAutomatedDiscoveryConfigurationErrorBody]:
        """Changes the configuration settings and status of automated sensitive data discovery for an organization or
        standalone account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/automated-discovery/configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AutomatedDiscoveryConfigurationRequest | AutomatedDiscoveryConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_automated_discovery_configuration_error_mapper,
            request_options=request_options,
        )
