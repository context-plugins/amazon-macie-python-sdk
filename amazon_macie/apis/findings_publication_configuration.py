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
from ..errors.get_findings_publication_configuration_error import (
    GetFindingsPublicationConfigurationErrorBody,
    get_findings_publication_configuration_error_mapper,
)
from ..errors.put_findings_publication_configuration_error import (
    PutFindingsPublicationConfigurationErrorBody,
    put_findings_publication_configuration_error_mapper,
)
from ..models.findings_publication_configuration_request import (
    FindingsPublicationConfigurationRequest,
    FindingsPublicationConfigurationRequestDict,
)
from ..models.get_findings_publication_configuration_response import GetFindingsPublicationConfigurationResponse
from ..server.server import Server


class FindingsPublicationConfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FindingsPublicationConfigurationWithRawResponse(client, server, auth)

    def get_findings_publication_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFindingsPublicationConfigurationResponse:
        """Retrieves the configuration settings for publishing findings to Security Hub.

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
        return unwrap(self._with_raw_response.get_findings_publication_configuration(request_options=request_options))

    def put_findings_publication_configuration(
        self,
        *,
        body: FindingsPublicationConfigurationRequest | FindingsPublicationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration settings for publishing findings to Security Hub.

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
            self._with_raw_response.put_findings_publication_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> FindingsPublicationConfigurationWithRawResponse:
        return self._with_raw_response


class AsyncFindingsPublicationConfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFindingsPublicationConfigurationWithRawResponse(client, server, auth)

    async def get_findings_publication_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFindingsPublicationConfigurationResponse:
        """Retrieves the configuration settings for publishing findings to Security Hub.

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
            await self._with_raw_response.get_findings_publication_configuration(request_options=request_options)
        )

    async def put_findings_publication_configuration(
        self,
        *,
        body: FindingsPublicationConfigurationRequest | FindingsPublicationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration settings for publishing findings to Security Hub.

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
            await self._with_raw_response.put_findings_publication_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFindingsPublicationConfigurationWithRawResponse:
        return self._with_raw_response


class FindingsPublicationConfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_findings_publication_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFindingsPublicationConfigurationResponse, GetFindingsPublicationConfigurationErrorBody]:
        """Retrieves the configuration settings for publishing findings to Security Hub.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findings-publication-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsPublicationConfigurationResponse],
            error_mapper=get_findings_publication_configuration_error_mapper,
            request_options=request_options,
        )

    def put_findings_publication_configuration(
        self,
        *,
        body: FindingsPublicationConfigurationRequest | FindingsPublicationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutFindingsPublicationConfigurationErrorBody]:
        """Updates the configuration settings for publishing findings to Security Hub.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/findings-publication-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FindingsPublicationConfigurationRequest | FindingsPublicationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_findings_publication_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncFindingsPublicationConfigurationWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def get_findings_publication_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFindingsPublicationConfigurationResponse, GetFindingsPublicationConfigurationErrorBody]:
        """Retrieves the configuration settings for publishing findings to Security Hub.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findings-publication-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsPublicationConfigurationResponse],
            error_mapper=get_findings_publication_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_findings_publication_configuration(
        self,
        *,
        body: FindingsPublicationConfigurationRequest | FindingsPublicationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutFindingsPublicationConfigurationErrorBody]:
        """Updates the configuration settings for publishing findings to Security Hub.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/findings-publication-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FindingsPublicationConfigurationRequest | FindingsPublicationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_findings_publication_configuration_error_mapper,
            request_options=request_options,
        )
