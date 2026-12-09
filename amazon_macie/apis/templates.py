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
from ..errors.get_sensitivity_inspection_template_error import (
    GetSensitivityInspectionTemplateErrorBody,
    get_sensitivity_inspection_template_error_mapper,
)
from ..errors.list_sensitivity_inspection_templates_error import (
    ListSensitivityInspectionTemplatesErrorBody,
    list_sensitivity_inspection_templates_error_mapper,
)
from ..errors.update_sensitivity_inspection_template_error import (
    UpdateSensitivityInspectionTemplateErrorBody,
    update_sensitivity_inspection_template_error_mapper,
)
from ..models.get_sensitivity_inspection_template_response import GetSensitivityInspectionTemplateResponse
from ..models.list_sensitivity_inspection_templates_response import ListSensitivityInspectionTemplatesResponse
from ..models.templates_sensitivity_inspections_request import (
    TemplatesSensitivityInspectionsRequest,
    TemplatesSensitivityInspectionsRequestDict,
)
from ..server.server import Server


class Templates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TemplatesWithRawResponse(client, server, auth)

    def get_sensitivity_inspection_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSensitivityInspectionTemplateResponse:
        """Retrieves the settings for the sensitivity inspection template for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_sensitivity_inspection_template(id_, request_options=request_options))

    def list_sensitivity_inspection_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSensitivityInspectionTemplatesResponse:
        """Retrieves a subset of information about the sensitivity inspection template for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_sensitivity_inspection_templates(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_sensitivity_inspection_template(
        self,
        id_: str,
        *,
        body: TemplatesSensitivityInspectionsRequest | TemplatesSensitivityInspectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the settings for the sensitivity inspection template for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_sensitivity_inspection_template(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TemplatesWithRawResponse:
        return self._with_raw_response


class AsyncTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTemplatesWithRawResponse(client, server, auth)

    async def get_sensitivity_inspection_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSensitivityInspectionTemplateResponse:
        """Retrieves the settings for the sensitivity inspection template for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_sensitivity_inspection_template(id_, request_options=request_options)
        )

    async def list_sensitivity_inspection_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSensitivityInspectionTemplatesResponse:
        """Retrieves a subset of information about the sensitivity inspection template for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_sensitivity_inspection_templates(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_sensitivity_inspection_template(
        self,
        id_: str,
        *,
        body: TemplatesSensitivityInspectionsRequest | TemplatesSensitivityInspectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the settings for the sensitivity inspection template for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_sensitivity_inspection_template(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTemplatesWithRawResponse:
        return self._with_raw_response


class TemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_sensitivity_inspection_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSensitivityInspectionTemplateResponse, GetSensitivityInspectionTemplateErrorBody]:
        """Retrieves the settings for the sensitivity inspection template for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/templates/sensitivity-inspections/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSensitivityInspectionTemplateResponse],
            error_mapper=get_sensitivity_inspection_template_error_mapper,
            request_options=request_options,
        )

    def list_sensitivity_inspection_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSensitivityInspectionTemplatesResponse, ListSensitivityInspectionTemplatesErrorBody]:
        """Retrieves a subset of information about the sensitivity inspection template for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/templates/sensitivity-inspections"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSensitivityInspectionTemplatesResponse],
            error_mapper=list_sensitivity_inspection_templates_error_mapper,
            request_options=request_options,
        )

    def update_sensitivity_inspection_template(
        self,
        id_: str,
        *,
        body: TemplatesSensitivityInspectionsRequest | TemplatesSensitivityInspectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSensitivityInspectionTemplateErrorBody]:
        """Updates the settings for the sensitivity inspection template for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/templates/sensitivity-inspections/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TemplatesSensitivityInspectionsRequest | TemplatesSensitivityInspectionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_sensitivity_inspection_template_error_mapper,
            request_options=request_options,
        )


class AsyncTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_sensitivity_inspection_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSensitivityInspectionTemplateResponse, GetSensitivityInspectionTemplateErrorBody]:
        """Retrieves the settings for the sensitivity inspection template for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/templates/sensitivity-inspections/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSensitivityInspectionTemplateResponse],
            error_mapper=get_sensitivity_inspection_template_error_mapper,
            request_options=request_options,
        )

    async def list_sensitivity_inspection_templates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSensitivityInspectionTemplatesResponse, ListSensitivityInspectionTemplatesErrorBody]:
        """Retrieves a subset of information about the sensitivity inspection template for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/templates/sensitivity-inspections"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSensitivityInspectionTemplatesResponse],
            error_mapper=list_sensitivity_inspection_templates_error_mapper,
            request_options=request_options,
        )

    async def update_sensitivity_inspection_template(
        self,
        id_: str,
        *,
        body: TemplatesSensitivityInspectionsRequest | TemplatesSensitivityInspectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSensitivityInspectionTemplateErrorBody]:
        """Updates the settings for the sensitivity inspection template for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/templates/sensitivity-inspections/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TemplatesSensitivityInspectionsRequest | TemplatesSensitivityInspectionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_sensitivity_inspection_template_error_mapper,
            request_options=request_options,
        )
