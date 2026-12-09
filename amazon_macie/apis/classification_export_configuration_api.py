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
from ..errors.get_classification_export_configuration_error import (
    GetClassificationExportConfigurationErrorBody,
    get_classification_export_configuration_error_mapper,
)
from ..errors.put_classification_export_configuration_error import (
    PutClassificationExportConfigurationErrorBody,
    put_classification_export_configuration_error_mapper,
)
from ..models.classification_export_configuration_request import (
    ClassificationExportConfigurationRequest,
    ClassificationExportConfigurationRequestDict,
)
from ..models.get_classification_export_configuration_response import GetClassificationExportConfigurationResponse
from ..models.put_classification_export_configuration_response import PutClassificationExportConfigurationResponse
from ..server.server import Server


class ClassificationExportConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClassificationExportConfigurationApiWithRawResponse(client, server, auth)

    def get_classification_export_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetClassificationExportConfigurationResponse:
        """Retrieves the configuration settings for storing data classification results.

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
        return unwrap(self._with_raw_response.get_classification_export_configuration(request_options=request_options))

    def put_classification_export_configuration(
        self,
        *,
        body: ClassificationExportConfigurationRequest | ClassificationExportConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutClassificationExportConfigurationResponse:
        """Adds or updates the configuration settings for storing data classification results.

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
            self._with_raw_response.put_classification_export_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ClassificationExportConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncClassificationExportConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClassificationExportConfigurationApiWithRawResponse(client, server, auth)

    async def get_classification_export_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetClassificationExportConfigurationResponse:
        """Retrieves the configuration settings for storing data classification results.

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
            await self._with_raw_response.get_classification_export_configuration(request_options=request_options)
        )

    async def put_classification_export_configuration(
        self,
        *,
        body: ClassificationExportConfigurationRequest | ClassificationExportConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutClassificationExportConfigurationResponse:
        """Adds or updates the configuration settings for storing data classification results.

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
            await self._with_raw_response.put_classification_export_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncClassificationExportConfigurationApiWithRawResponse:
        return self._with_raw_response


class ClassificationExportConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_classification_export_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetClassificationExportConfigurationResponse, GetClassificationExportConfigurationErrorBody]:
        """Retrieves the configuration settings for storing data classification results.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/classification-export-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetClassificationExportConfigurationResponse],
            error_mapper=get_classification_export_configuration_error_mapper,
            request_options=request_options,
        )

    def put_classification_export_configuration(
        self,
        *,
        body: ClassificationExportConfigurationRequest | ClassificationExportConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutClassificationExportConfigurationResponse, PutClassificationExportConfigurationErrorBody]:
        """Adds or updates the configuration settings for storing data classification results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/classification-export-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ClassificationExportConfigurationRequest | ClassificationExportConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutClassificationExportConfigurationResponse],
            error_mapper=put_classification_export_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncClassificationExportConfigurationApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def get_classification_export_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetClassificationExportConfigurationResponse, GetClassificationExportConfigurationErrorBody]:
        """Retrieves the configuration settings for storing data classification results.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/classification-export-configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetClassificationExportConfigurationResponse],
            error_mapper=get_classification_export_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_classification_export_configuration(
        self,
        *,
        body: ClassificationExportConfigurationRequest | ClassificationExportConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutClassificationExportConfigurationResponse, PutClassificationExportConfigurationErrorBody]:
        """Adds or updates the configuration settings for storing data classification results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/classification-export-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ClassificationExportConfigurationRequest | ClassificationExportConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutClassificationExportConfigurationResponse],
            error_mapper=put_classification_export_configuration_error_mapper,
            request_options=request_options,
        )
