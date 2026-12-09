from __future__ import annotations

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
from ..errors.get_reveal_configuration_error import (
    GetRevealConfigurationErrorBody,
    get_reveal_configuration_error_mapper,
)
from ..errors.update_reveal_configuration_error import (
    UpdateRevealConfigurationErrorBody,
    update_reveal_configuration_error_mapper,
)
from ..models.get_reveal_configuration_response import GetRevealConfigurationResponse
from ..models.reveal_configuration_request import RevealConfigurationRequest, RevealConfigurationRequestDict
from ..models.update_reveal_configuration_response import UpdateRevealConfigurationResponse
from ..server.server import Server


class RevealConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RevealConfigurationApiWithRawResponse(client, server, auth)

    def get_reveal_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRevealConfigurationResponse:
        """Retrieves the status and configuration settings for retrieving occurrences of sensitive data reported by
        findings.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_reveal_configuration(request_options=request_options))

    def update_reveal_configuration(
        self,
        *,
        body: RevealConfigurationRequest | RevealConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRevealConfigurationResponse:
        """Updates the status and configuration settings for retrieving occurrences of sensitive data reported by
        findings.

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
        return unwrap(self._with_raw_response.update_reveal_configuration(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RevealConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncRevealConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRevealConfigurationApiWithRawResponse(client, server, auth)

    async def get_reveal_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRevealConfigurationResponse:
        """Retrieves the status and configuration settings for retrieving occurrences of sensitive data reported by
        findings.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_reveal_configuration(request_options=request_options))

    async def update_reveal_configuration(
        self,
        *,
        body: RevealConfigurationRequest | RevealConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRevealConfigurationResponse:
        """Updates the status and configuration settings for retrieving occurrences of sensitive data reported by
        findings.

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
            await self._with_raw_response.update_reveal_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRevealConfigurationApiWithRawResponse:
        return self._with_raw_response


class RevealConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_reveal_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRevealConfigurationResponse, GetRevealConfigurationErrorBody]:
        """Retrieves the status and configuration settings for retrieving occurrences of sensitive data reported by
        findings.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reveal-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRevealConfigurationResponse],
            error_mapper=get_reveal_configuration_error_mapper,
            request_options=request_options,
        )

    def update_reveal_configuration(
        self,
        *,
        body: RevealConfigurationRequest | RevealConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRevealConfigurationResponse, UpdateRevealConfigurationErrorBody]:
        """Updates the status and configuration settings for retrieving occurrences of sensitive data reported by
        findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/reveal-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RevealConfigurationRequest | RevealConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRevealConfigurationResponse],
            error_mapper=update_reveal_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncRevealConfigurationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_reveal_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRevealConfigurationResponse, GetRevealConfigurationErrorBody]:
        """Retrieves the status and configuration settings for retrieving occurrences of sensitive data reported by
        findings.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/reveal-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRevealConfigurationResponse],
            error_mapper=get_reveal_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_reveal_configuration(
        self,
        *,
        body: RevealConfigurationRequest | RevealConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRevealConfigurationResponse, UpdateRevealConfigurationErrorBody]:
        """Updates the status and configuration settings for retrieving occurrences of sensitive data reported by
        findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/reveal-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RevealConfigurationRequest | RevealConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRevealConfigurationResponse],
            error_mapper=update_reveal_configuration_error_mapper,
            request_options=request_options,
        )
