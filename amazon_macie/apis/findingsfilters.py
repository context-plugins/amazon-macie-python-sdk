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
from ..errors.create_findings_filter_error import CreateFindingsFilterErrorBody, create_findings_filter_error_mapper
from ..errors.delete_findings_filter_error import DeleteFindingsFilterErrorBody, delete_findings_filter_error_mapper
from ..errors.get_findings_filter_error import GetFindingsFilterErrorBody, get_findings_filter_error_mapper
from ..errors.list_findings_filters_error import ListFindingsFiltersErrorBody, list_findings_filters_error_mapper
from ..errors.update_findings_filter_error import UpdateFindingsFilterErrorBody, update_findings_filter_error_mapper
from ..models.create_findings_filter_response import CreateFindingsFilterResponse
from ..models.findingsfilters_request import FindingsfiltersRequest, FindingsfiltersRequestDict
from ..models.findingsfilters_request_update_findings_filter import (
    FindingsfiltersRequestUpdateFindingsFilter,
    FindingsfiltersRequestUpdateFindingsFilterDict,
)
from ..models.get_findings_filter_response import GetFindingsFilterResponse
from ..models.list_findings_filters_response import ListFindingsFiltersResponse
from ..models.update_findings_filter_response import UpdateFindingsFilterResponse
from ..server.server import Server


class Findingsfilters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FindingsfiltersWithRawResponse(client, server, auth)

    def create_findings_filter(
        self,
        *,
        body: FindingsfiltersRequest | FindingsfiltersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFindingsFilterResponse:
        """Creates and defines the criteria and other settings for a findings filter.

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
        return unwrap(self._with_raw_response.create_findings_filter(body=body, request_options=request_options))

    def delete_findings_filter(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_findings_filter(id_, request_options=request_options))

    def get_findings_filter(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFindingsFilterResponse:
        """Retrieves the criteria and other settings for a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_findings_filter(id_, request_options=request_options))

    def list_findings_filters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFindingsFiltersResponse:
        """Retrieves a subset of information about all the findings filters for an account.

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
            self._with_raw_response.list_findings_filters(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_findings_filter(
        self,
        id_: str,
        *,
        body: FindingsfiltersRequestUpdateFindingsFilter | FindingsfiltersRequestUpdateFindingsFilterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateFindingsFilterResponse:
        """Updates the criteria and other settings for a findings filter.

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
        return unwrap(self._with_raw_response.update_findings_filter(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FindingsfiltersWithRawResponse:
        return self._with_raw_response


class AsyncFindingsfilters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFindingsfiltersWithRawResponse(client, server, auth)

    async def create_findings_filter(
        self,
        *,
        body: FindingsfiltersRequest | FindingsfiltersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFindingsFilterResponse:
        """Creates and defines the criteria and other settings for a findings filter.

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
        return unwrap(await self._with_raw_response.create_findings_filter(body=body, request_options=request_options))

    async def delete_findings_filter(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_findings_filter(id_, request_options=request_options))

    async def get_findings_filter(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFindingsFilterResponse:
        """Retrieves the criteria and other settings for a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_findings_filter(id_, request_options=request_options))

    async def list_findings_filters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFindingsFiltersResponse:
        """Retrieves a subset of information about all the findings filters for an account.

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
            await self._with_raw_response.list_findings_filters(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_findings_filter(
        self,
        id_: str,
        *,
        body: FindingsfiltersRequestUpdateFindingsFilter | FindingsfiltersRequestUpdateFindingsFilterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateFindingsFilterResponse:
        """Updates the criteria and other settings for a findings filter.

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
            await self._with_raw_response.update_findings_filter(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncFindingsfiltersWithRawResponse:
        return self._with_raw_response


class FindingsfiltersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_findings_filter(
        self,
        *,
        body: FindingsfiltersRequest | FindingsfiltersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFindingsFilterResponse, CreateFindingsFilterErrorBody]:
        """Creates and defines the criteria and other settings for a findings filter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findingsfilters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsfiltersRequest | FindingsfiltersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFindingsFilterResponse],
            error_mapper=create_findings_filter_error_mapper,
            request_options=request_options,
        )

    def delete_findings_filter(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFindingsFilterErrorBody]:
        """Deletes a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/findingsfilters/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_findings_filter_error_mapper,
            request_options=request_options,
        )

    def get_findings_filter(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFindingsFilterResponse, GetFindingsFilterErrorBody]:
        """Retrieves the criteria and other settings for a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findingsfilters/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsFilterResponse],
            error_mapper=get_findings_filter_error_mapper,
            request_options=request_options,
        )

    def list_findings_filters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsFiltersResponse, ListFindingsFiltersErrorBody]:
        """Retrieves a subset of information about all the findings filters for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findingsfilters"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFindingsFiltersResponse],
            error_mapper=list_findings_filters_error_mapper,
            request_options=request_options,
        )

    def update_findings_filter(
        self,
        id_: str,
        *,
        body: FindingsfiltersRequestUpdateFindingsFilter | FindingsfiltersRequestUpdateFindingsFilterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFindingsFilterResponse, UpdateFindingsFilterErrorBody]:
        """Updates the criteria and other settings for a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/findingsfilters/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FindingsfiltersRequestUpdateFindingsFilter | FindingsfiltersRequestUpdateFindingsFilterDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateFindingsFilterResponse],
            error_mapper=update_findings_filter_error_mapper,
            request_options=request_options,
        )


class AsyncFindingsfiltersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_findings_filter(
        self,
        *,
        body: FindingsfiltersRequest | FindingsfiltersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFindingsFilterResponse, CreateFindingsFilterErrorBody]:
        """Creates and defines the criteria and other settings for a findings filter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findingsfilters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsfiltersRequest | FindingsfiltersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFindingsFilterResponse],
            error_mapper=create_findings_filter_error_mapper,
            request_options=request_options,
        )

    async def delete_findings_filter(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFindingsFilterErrorBody]:
        """Deletes a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/findingsfilters/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_findings_filter_error_mapper,
            request_options=request_options,
        )

    async def get_findings_filter(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFindingsFilterResponse, GetFindingsFilterErrorBody]:
        """Retrieves the criteria and other settings for a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findingsfilters/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsFilterResponse],
            error_mapper=get_findings_filter_error_mapper,
            request_options=request_options,
        )

    async def list_findings_filters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsFiltersResponse, ListFindingsFiltersErrorBody]:
        """Retrieves a subset of information about all the findings filters for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findingsfilters"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFindingsFiltersResponse],
            error_mapper=list_findings_filters_error_mapper,
            request_options=request_options,
        )

    async def update_findings_filter(
        self,
        id_: str,
        *,
        body: FindingsfiltersRequestUpdateFindingsFilter | FindingsfiltersRequestUpdateFindingsFilterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFindingsFilterResponse, UpdateFindingsFilterErrorBody]:
        """Updates the criteria and other settings for a findings filter.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/findingsfilters/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FindingsfiltersRequestUpdateFindingsFilter | FindingsfiltersRequestUpdateFindingsFilterDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateFindingsFilterResponse],
            error_mapper=update_findings_filter_error_mapper,
            request_options=request_options,
        )
