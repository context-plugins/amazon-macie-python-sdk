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
from ..errors.disable_macie_error import DisableMacieErrorBody, disable_macie_error_mapper
from ..errors.enable_macie_error import EnableMacieErrorBody, enable_macie_error_mapper
from ..errors.get_macie_session_error import GetMacieSessionErrorBody, get_macie_session_error_mapper
from ..errors.update_macie_session_error import UpdateMacieSessionErrorBody, update_macie_session_error_mapper
from ..errors.update_member_session_error import UpdateMemberSessionErrorBody, update_member_session_error_mapper
from ..models.get_macie_session_response import GetMacieSessionResponse
from ..models.macie_members_request import MacieMembersRequest, MacieMembersRequestDict
from ..models.macie_request import MacieRequest, MacieRequestDict
from ..models.macie_request_update_macie_session import (
    MacieRequestUpdateMacieSession,
    MacieRequestUpdateMacieSessionDict,
)
from ..server.server import Server


class Macie:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MacieWithRawResponse(client, server, auth)

    def disable_macie(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Disables Amazon Macie and deletes all settings and resources for a Macie account.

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
        return unwrap(self._with_raw_response.disable_macie(request_options=request_options))

    def enable_macie(
        self,
        *,
        body: MacieRequest | MacieRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables Amazon Macie and specifies the configuration settings for a Macie account.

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
        return unwrap(self._with_raw_response.enable_macie(body=body, request_options=request_options))

    def get_macie_session(self, *, request_options: RequestOptionsOrDict | None = None) -> GetMacieSessionResponse:
        """Retrieves the status and configuration settings for an Amazon Macie account.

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
        return unwrap(self._with_raw_response.get_macie_session(request_options=request_options))

    def update_macie_session(
        self,
        *,
        body: MacieRequestUpdateMacieSession | MacieRequestUpdateMacieSessionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Suspends or re-enables Amazon Macie, or updates the configuration settings for a Macie account.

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
        return unwrap(self._with_raw_response.update_macie_session(body=body, request_options=request_options))

    def update_member_session(
        self,
        id_: str,
        *,
        body: MacieMembersRequest | MacieMembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables an Amazon Macie administrator to suspend or re-enable Macie for a member account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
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
        return unwrap(self._with_raw_response.update_member_session(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MacieWithRawResponse:
        return self._with_raw_response


class AsyncMacie:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMacieWithRawResponse(client, server, auth)

    async def disable_macie(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Disables Amazon Macie and deletes all settings and resources for a Macie account.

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
        return unwrap(await self._with_raw_response.disable_macie(request_options=request_options))

    async def enable_macie(
        self,
        *,
        body: MacieRequest | MacieRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables Amazon Macie and specifies the configuration settings for a Macie account.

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
        return unwrap(await self._with_raw_response.enable_macie(body=body, request_options=request_options))

    async def get_macie_session(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMacieSessionResponse:
        """Retrieves the status and configuration settings for an Amazon Macie account.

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
        return unwrap(await self._with_raw_response.get_macie_session(request_options=request_options))

    async def update_macie_session(
        self,
        *,
        body: MacieRequestUpdateMacieSession | MacieRequestUpdateMacieSessionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Suspends or re-enables Amazon Macie, or updates the configuration settings for a Macie account.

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
        return unwrap(await self._with_raw_response.update_macie_session(body=body, request_options=request_options))

    async def update_member_session(
        self,
        id_: str,
        *,
        body: MacieMembersRequest | MacieMembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables an Amazon Macie administrator to suspend or re-enable Macie for a member account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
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
            await self._with_raw_response.update_member_session(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMacieWithRawResponse:
        return self._with_raw_response


class MacieWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_macie(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisableMacieErrorBody]:
        """Disables Amazon Macie and deletes all settings and resources for a Macie account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/macie"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disable_macie_error_mapper,
            request_options=request_options,
        )

    def enable_macie(
        self,
        *,
        body: MacieRequest | MacieRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], EnableMacieErrorBody]:
        """Enables Amazon Macie and specifies the configuration settings for a Macie account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/macie"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MacieRequest | MacieRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=enable_macie_error_mapper,
            request_options=request_options,
        )

    def get_macie_session(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMacieSessionResponse, GetMacieSessionErrorBody]:
        """Retrieves the status and configuration settings for an Amazon Macie account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/macie"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMacieSessionResponse],
            error_mapper=get_macie_session_error_mapper,
            request_options=request_options,
        )

    def update_macie_session(
        self,
        *,
        body: MacieRequestUpdateMacieSession | MacieRequestUpdateMacieSessionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMacieSessionErrorBody]:
        """Suspends or re-enables Amazon Macie, or updates the configuration settings for a Macie account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/macie"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MacieRequestUpdateMacieSession | MacieRequestUpdateMacieSessionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_macie_session_error_mapper,
            request_options=request_options,
        )

    def update_member_session(
        self,
        id_: str,
        *,
        body: MacieMembersRequest | MacieMembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMemberSessionErrorBody]:
        """Enables an Amazon Macie administrator to suspend or re-enable Macie for a member account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/macie/members/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MacieMembersRequest | MacieMembersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_member_session_error_mapper,
            request_options=request_options,
        )


class AsyncMacieWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable_macie(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisableMacieErrorBody]:
        """Disables Amazon Macie and deletes all settings and resources for a Macie account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/macie"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disable_macie_error_mapper,
            request_options=request_options,
        )

    async def enable_macie(
        self,
        *,
        body: MacieRequest | MacieRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], EnableMacieErrorBody]:
        """Enables Amazon Macie and specifies the configuration settings for a Macie account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/macie"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MacieRequest | MacieRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=enable_macie_error_mapper,
            request_options=request_options,
        )

    async def get_macie_session(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMacieSessionResponse, GetMacieSessionErrorBody]:
        """Retrieves the status and configuration settings for an Amazon Macie account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/macie"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMacieSessionResponse],
            error_mapper=get_macie_session_error_mapper,
            request_options=request_options,
        )

    async def update_macie_session(
        self,
        *,
        body: MacieRequestUpdateMacieSession | MacieRequestUpdateMacieSessionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMacieSessionErrorBody]:
        """Suspends or re-enables Amazon Macie, or updates the configuration settings for a Macie account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/macie"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MacieRequestUpdateMacieSession | MacieRequestUpdateMacieSessionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_macie_session_error_mapper,
            request_options=request_options,
        )

    async def update_member_session(
        self,
        id_: str,
        *,
        body: MacieMembersRequest | MacieMembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMemberSessionErrorBody]:
        """Enables an Amazon Macie administrator to suspend or re-enable Macie for a member account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/macie/members/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MacieMembersRequest | MacieMembersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_member_session_error_mapper,
            request_options=request_options,
        )
