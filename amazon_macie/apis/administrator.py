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
    json_decoder,
    param,
    unwrap,
)
from ..errors.disassociate_from_administrator_account_error import (
    DisassociateFromAdministratorAccountErrorBody,
    disassociate_from_administrator_account_error_mapper,
)
from ..errors.get_administrator_account_error import (
    GetAdministratorAccountErrorBody,
    get_administrator_account_error_mapper,
)
from ..models.get_administrator_account_response import GetAdministratorAccountResponse
from ..server.server import Server


class Administrator:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AdministratorWithRawResponse(client, server, auth)

    def disassociate_from_administrator_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a member account from its Amazon Macie administrator account.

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
        return unwrap(self._with_raw_response.disassociate_from_administrator_account(request_options=request_options))

    def get_administrator_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAdministratorAccountResponse:
        """Retrieves information about the Amazon Macie administrator account for an account.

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
        return unwrap(self._with_raw_response.get_administrator_account(request_options=request_options))

    @property
    def with_raw_response(self) -> AdministratorWithRawResponse:
        return self._with_raw_response


class AsyncAdministrator:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAdministratorWithRawResponse(client, server, auth)

    async def disassociate_from_administrator_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a member account from its Amazon Macie administrator account.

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
            await self._with_raw_response.disassociate_from_administrator_account(request_options=request_options)
        )

    async def get_administrator_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAdministratorAccountResponse:
        """Retrieves information about the Amazon Macie administrator account for an account.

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
        return unwrap(await self._with_raw_response.get_administrator_account(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAdministratorWithRawResponse:
        return self._with_raw_response


class AdministratorWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disassociate_from_administrator_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromAdministratorAccountErrorBody]:
        """Disassociates a member account from its Amazon Macie administrator account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/administrator/disassociate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_administrator_account_error_mapper,
            request_options=request_options,
        )

    def get_administrator_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAdministratorAccountResponse, GetAdministratorAccountErrorBody]:
        """Retrieves information about the Amazon Macie administrator account for an account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/administrator"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAdministratorAccountResponse],
            error_mapper=get_administrator_account_error_mapper,
            request_options=request_options,
        )


class AsyncAdministratorWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disassociate_from_administrator_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromAdministratorAccountErrorBody]:
        """Disassociates a member account from its Amazon Macie administrator account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/administrator/disassociate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_administrator_account_error_mapper,
            request_options=request_options,
        )

    async def get_administrator_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAdministratorAccountResponse, GetAdministratorAccountErrorBody]:
        """Retrieves information about the Amazon Macie administrator account for an account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/administrator"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAdministratorAccountResponse],
            error_mapper=get_administrator_account_error_mapper,
            request_options=request_options,
        )
