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
from ..errors.describe_organization_configuration_error import (
    DescribeOrganizationConfigurationErrorBody,
    describe_organization_configuration_error_mapper,
)
from ..errors.disable_organization_admin_account_error import (
    DisableOrganizationAdminAccountErrorBody,
    disable_organization_admin_account_error_mapper,
)
from ..errors.enable_organization_admin_account_error import (
    EnableOrganizationAdminAccountErrorBody,
    enable_organization_admin_account_error_mapper,
)
from ..errors.list_organization_admin_accounts_error import (
    ListOrganizationAdminAccountsErrorBody,
    list_organization_admin_accounts_error_mapper,
)
from ..errors.update_organization_configuration_error import (
    UpdateOrganizationConfigurationErrorBody,
    update_organization_configuration_error_mapper,
)
from ..models.admin_configuration_request import AdminConfigurationRequest, AdminConfigurationRequestDict
from ..models.admin_request import AdminRequest, AdminRequestDict
from ..models.describe_organization_configuration_response import DescribeOrganizationConfigurationResponse
from ..models.list_organization_admin_accounts_response import ListOrganizationAdminAccountsResponse
from ..server.server import Server


class Admin:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AdminWithRawResponse(client, server, auth)

    def describe_organization_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeOrganizationConfigurationResponse:
        """Retrieves the Amazon Macie configuration settings for an organization in Organizations.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_organization_configuration(request_options=request_options))

    def disable_organization_admin_account(
        self, admin_account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disables an account as the delegated Amazon Macie administrator account for an organization in Organizations.

        Args:
            admin_account_id: The Amazon Web Services account ID of the delegated Amazon Macie administrator account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disable_organization_admin_account(
                admin_account_id, request_options=request_options
            ),
        )

    def enable_organization_admin_account(
        self,
        *,
        body: AdminRequest | AdminRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Designates an account as the delegated Amazon Macie administrator account for an organization in
        Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.enable_organization_admin_account(body=body, request_options=request_options)
        )

    def list_organization_admin_accounts(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListOrganizationAdminAccountsResponse:
        """Retrieves information about the delegated Amazon Macie administrator account for an organization in
        Organizations.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_organization_admin_accounts(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_organization_configuration(
        self,
        *,
        body: AdminConfigurationRequest | AdminConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the Amazon Macie configuration settings for an organization in Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_organization_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AdminWithRawResponse:
        return self._with_raw_response


class AsyncAdmin:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAdminWithRawResponse(client, server, auth)

    async def describe_organization_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeOrganizationConfigurationResponse:
        """Retrieves the Amazon Macie configuration settings for an organization in Organizations.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_organization_configuration(request_options=request_options)
        )

    async def disable_organization_admin_account(
        self, admin_account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disables an account as the delegated Amazon Macie administrator account for an organization in Organizations.

        Args:
            admin_account_id: The Amazon Web Services account ID of the delegated Amazon Macie administrator account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disable_organization_admin_account(
                admin_account_id, request_options=request_options
            ),
        )

    async def enable_organization_admin_account(
        self,
        *,
        body: AdminRequest | AdminRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Designates an account as the delegated Amazon Macie administrator account for an organization in
        Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.enable_organization_admin_account(body=body, request_options=request_options)
        )

    async def list_organization_admin_accounts(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListOrganizationAdminAccountsResponse:
        """Retrieves information about the delegated Amazon Macie administrator account for an organization in
        Organizations.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_organization_admin_accounts(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_organization_configuration(
        self,
        *,
        body: AdminConfigurationRequest | AdminConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the Amazon Macie configuration settings for an organization in Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_organization_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAdminWithRawResponse:
        return self._with_raw_response


class AdminWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_organization_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]:
        """Retrieves the Amazon Macie configuration settings for an organization in Organizations.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/admin/configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration_error_mapper,
            request_options=request_options,
        )

    def disable_organization_admin_account(
        self, admin_account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisableOrganizationAdminAccountErrorBody]:
        """Disables an account as the delegated Amazon Macie administrator account for an organization in Organizations.

        Args:
            admin_account_id: The Amazon Web Services account ID of the delegated Amazon Macie administrator account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/admin"),
            query_params=[param[str]("adminAccountId", admin_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    def enable_organization_admin_account(
        self,
        *,
        body: AdminRequest | AdminRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], EnableOrganizationAdminAccountErrorBody]:
        """Designates an account as the delegated Amazon Macie administrator account for an organization in
        Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/admin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdminRequest | AdminRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=enable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    def list_organization_admin_accounts(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]:
        """Retrieves information about the delegated Amazon Macie administrator account for an organization in
        Organizations.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/admin"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListOrganizationAdminAccountsResponse],
            error_mapper=list_organization_admin_accounts_error_mapper,
            request_options=request_options,
        )

    def update_organization_configuration(
        self,
        *,
        body: AdminConfigurationRequest | AdminConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateOrganizationConfigurationErrorBody]:
        """Updates the Amazon Macie configuration settings for an organization in Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/admin/configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdminConfigurationRequest | AdminConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_organization_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncAdminWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_organization_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]:
        """Retrieves the Amazon Macie configuration settings for an organization in Organizations.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/admin/configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration_error_mapper,
            request_options=request_options,
        )

    async def disable_organization_admin_account(
        self, admin_account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisableOrganizationAdminAccountErrorBody]:
        """Disables an account as the delegated Amazon Macie administrator account for an organization in Organizations.

        Args:
            admin_account_id: The Amazon Web Services account ID of the delegated Amazon Macie administrator account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/admin"),
            query_params=[param[str]("adminAccountId", admin_account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    async def enable_organization_admin_account(
        self,
        *,
        body: AdminRequest | AdminRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], EnableOrganizationAdminAccountErrorBody]:
        """Designates an account as the delegated Amazon Macie administrator account for an organization in
        Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/admin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdminRequest | AdminRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=enable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    async def list_organization_admin_accounts(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]:
        """Retrieves information about the delegated Amazon Macie administrator account for an organization in
        Organizations.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/admin"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListOrganizationAdminAccountsResponse],
            error_mapper=list_organization_admin_accounts_error_mapper,
            request_options=request_options,
        )

    async def update_organization_configuration(
        self,
        *,
        body: AdminConfigurationRequest | AdminConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateOrganizationConfigurationErrorBody]:
        """Updates the Amazon Macie configuration settings for an organization in Organizations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/admin/configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdminConfigurationRequest | AdminConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_organization_configuration_error_mapper,
            request_options=request_options,
        )
