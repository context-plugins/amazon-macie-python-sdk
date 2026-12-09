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
from ..errors.disassociate_from_master_account_error import (
    DisassociateFromMasterAccountErrorBody,
    disassociate_from_master_account_error_mapper,
)
from ..errors.get_master_account_error import GetMasterAccountErrorBody, get_master_account_error_mapper
from ..models.get_master_account_response import GetMasterAccountResponse
from ..server.server import Server


class Master:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MasterWithRawResponse(client, server, auth)

    def disassociate_from_master_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """(Deprecated) Disassociates a member account from its Amazon Macie administrator account. This operation has
        been replaced by the DisassociateFromAdministratorAccount operation.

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
        return unwrap(self._with_raw_response.disassociate_from_master_account(request_options=request_options))

    def get_master_account(self, *, request_options: RequestOptionsOrDict | None = None) -> GetMasterAccountResponse:
        """(Deprecated) Retrieves information about the Amazon Macie administrator account for an account. This
        operation has been replaced by the GetAdministratorAccount operation.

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
        return unwrap(self._with_raw_response.get_master_account(request_options=request_options))

    @property
    def with_raw_response(self) -> MasterWithRawResponse:
        return self._with_raw_response


class AsyncMaster:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMasterWithRawResponse(client, server, auth)

    async def disassociate_from_master_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """(Deprecated) Disassociates a member account from its Amazon Macie administrator account. This operation has
        been replaced by the DisassociateFromAdministratorAccount operation.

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
        return unwrap(await self._with_raw_response.disassociate_from_master_account(request_options=request_options))

    async def get_master_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMasterAccountResponse:
        """(Deprecated) Retrieves information about the Amazon Macie administrator account for an account. This
        operation has been replaced by the GetAdministratorAccount operation.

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
        return unwrap(await self._with_raw_response.get_master_account(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMasterWithRawResponse:
        return self._with_raw_response


class MasterWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disassociate_from_master_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromMasterAccountErrorBody]:
        """(Deprecated) Disassociates a member account from its Amazon Macie administrator account. This operation has
        been replaced by the DisassociateFromAdministratorAccount operation.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/master/disassociate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_master_account_error_mapper,
            request_options=request_options,
        )

    def get_master_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMasterAccountResponse, GetMasterAccountErrorBody]:
        """(Deprecated) Retrieves information about the Amazon Macie administrator account for an account. This
        operation has been replaced by the GetAdministratorAccount operation.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/master"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMasterAccountResponse],
            error_mapper=get_master_account_error_mapper,
            request_options=request_options,
        )


class AsyncMasterWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disassociate_from_master_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromMasterAccountErrorBody]:
        """(Deprecated) Disassociates a member account from its Amazon Macie administrator account. This operation has
        been replaced by the DisassociateFromAdministratorAccount operation.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/master/disassociate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_master_account_error_mapper,
            request_options=request_options,
        )

    async def get_master_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMasterAccountResponse, GetMasterAccountErrorBody]:
        """(Deprecated) Retrieves information about the Amazon Macie administrator account for an account. This
        operation has been replaced by the GetAdministratorAccount operation.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/master"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMasterAccountResponse],
            error_mapper=get_master_account_error_mapper,
            request_options=request_options,
        )
