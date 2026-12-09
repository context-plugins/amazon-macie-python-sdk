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
from ..errors.create_allow_list_error import CreateAllowListErrorBody, create_allow_list_error_mapper
from ..errors.delete_allow_list_error import DeleteAllowListErrorBody, delete_allow_list_error_mapper
from ..errors.get_allow_list_error import GetAllowListErrorBody, get_allow_list_error_mapper
from ..errors.list_allow_lists_error import ListAllowListsErrorBody, list_allow_lists_error_mapper
from ..errors.update_allow_list_error import UpdateAllowListErrorBody, update_allow_list_error_mapper
from ..models.allow_lists_request import AllowListsRequest, AllowListsRequestDict
from ..models.allow_lists_request_update_allow_list import (
    AllowListsRequestUpdateAllowList,
    AllowListsRequestUpdateAllowListDict,
)
from ..models.create_allow_list_response import CreateAllowListResponse
from ..models.get_allow_list_response import GetAllowListResponse
from ..models.list_allow_lists_response import ListAllowListsResponse
from ..models.update_allow_list_response import UpdateAllowListResponse
from ..server.server import Server


class AllowLists:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AllowListsWithRawResponse(client, server, auth)

    def create_allow_list(
        self,
        *,
        body: AllowListsRequest | AllowListsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAllowListResponse:
        """Creates and defines the settings for an allow list.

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
        return unwrap(self._with_raw_response.create_allow_list(body=body, request_options=request_options))

    def delete_allow_list(
        self, id_: str, *, ignore_job_checks: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an allow list.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            ignore_job_checks: Specifies whether to force deletion of the allow list, even if active classification jobs
                are configured to use the list. When you try to delete an allow list, Amazon Macie checks for
                classification jobs that use the list and have a status other than COMPLETE or CANCELLED. By default,
                Macie rejects your request if any jobs meet these criteria. To skip these checks and delete the list,
                set this value to true. To delete the list only if no active jobs are configured to use it, set this
                value to false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_allow_list(
                id_, ignore_job_checks=ignore_job_checks, request_options=request_options
            ),
        )

    def get_allow_list(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAllowListResponse:
        """Retrieves the settings and status of an allow list.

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
        return unwrap(self._with_raw_response.get_allow_list(id_, request_options=request_options))

    def list_allow_lists(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAllowListsResponse:
        """Retrieves a subset of information about all the allow lists for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_allow_lists(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_allow_list(
        self,
        id_: str,
        *,
        body: AllowListsRequestUpdateAllowList | AllowListsRequestUpdateAllowListDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAllowListResponse:
        """Updates the settings for an allow list.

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
        return unwrap(self._with_raw_response.update_allow_list(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AllowListsWithRawResponse:
        return self._with_raw_response


class AsyncAllowLists:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAllowListsWithRawResponse(client, server, auth)

    async def create_allow_list(
        self,
        *,
        body: AllowListsRequest | AllowListsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAllowListResponse:
        """Creates and defines the settings for an allow list.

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
        return unwrap(await self._with_raw_response.create_allow_list(body=body, request_options=request_options))

    async def delete_allow_list(
        self,
        id_: str,
        *,
        ignore_job_checks: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an allow list.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            ignore_job_checks: Specifies whether to force deletion of the allow list, even if active classification jobs
                are configured to use the list. When you try to delete an allow list, Amazon Macie checks for
                classification jobs that use the list and have a status other than COMPLETE or CANCELLED. By default,
                Macie rejects your request if any jobs meet these criteria. To skip these checks and delete the list,
                set this value to true. To delete the list only if no active jobs are configured to use it, set this
                value to false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_allow_list(
                id_, ignore_job_checks=ignore_job_checks, request_options=request_options
            ),
        )

    async def get_allow_list(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAllowListResponse:
        """Retrieves the settings and status of an allow list.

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
        return unwrap(await self._with_raw_response.get_allow_list(id_, request_options=request_options))

    async def list_allow_lists(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAllowListsResponse:
        """Retrieves a subset of information about all the allow lists for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_allow_lists(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_allow_list(
        self,
        id_: str,
        *,
        body: AllowListsRequestUpdateAllowList | AllowListsRequestUpdateAllowListDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAllowListResponse:
        """Updates the settings for an allow list.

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
        return unwrap(await self._with_raw_response.update_allow_list(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAllowListsWithRawResponse:
        return self._with_raw_response


class AllowListsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_allow_list(
        self,
        *,
        body: AllowListsRequest | AllowListsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAllowListResponse, CreateAllowListErrorBody]:
        """Creates and defines the settings for an allow list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/allow-lists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AllowListsRequest | AllowListsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAllowListResponse],
            error_mapper=create_allow_list_error_mapper,
            request_options=request_options,
        )

    def delete_allow_list(
        self, id_: str, *, ignore_job_checks: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAllowListErrorBody]:
        """Deletes an allow list.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            ignore_job_checks: Specifies whether to force deletion of the allow list, even if active classification jobs
                are configured to use the list. When you try to delete an allow list, Amazon Macie checks for
                classification jobs that use the list and have a status other than COMPLETE or CANCELLED. By default,
                Macie rejects your request if any jobs meet these criteria. To skip these checks and delete the list,
                set this value to true. To delete the list only if no active jobs are configured to use it, set this
                value to false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/allow-lists/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("ignoreJobChecks", ignore_job_checks)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_allow_list_error_mapper,
            request_options=request_options,
        )

    def get_allow_list(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAllowListResponse, GetAllowListErrorBody]:
        """Retrieves the settings and status of an allow list.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/allow-lists/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAllowListResponse],
            error_mapper=get_allow_list_error_mapper,
            request_options=request_options,
        )

    def list_allow_lists(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAllowListsResponse, ListAllowListsErrorBody]:
        """Retrieves a subset of information about all the allow lists for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/allow-lists"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAllowListsResponse],
            error_mapper=list_allow_lists_error_mapper,
            request_options=request_options,
        )

    def update_allow_list(
        self,
        id_: str,
        *,
        body: AllowListsRequestUpdateAllowList | AllowListsRequestUpdateAllowListDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAllowListResponse, UpdateAllowListErrorBody]:
        """Updates the settings for an allow list.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/allow-lists/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AllowListsRequestUpdateAllowList | AllowListsRequestUpdateAllowListDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAllowListResponse],
            error_mapper=update_allow_list_error_mapper,
            request_options=request_options,
        )


class AsyncAllowListsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_allow_list(
        self,
        *,
        body: AllowListsRequest | AllowListsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAllowListResponse, CreateAllowListErrorBody]:
        """Creates and defines the settings for an allow list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/allow-lists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AllowListsRequest | AllowListsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAllowListResponse],
            error_mapper=create_allow_list_error_mapper,
            request_options=request_options,
        )

    async def delete_allow_list(
        self,
        id_: str,
        *,
        ignore_job_checks: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAllowListErrorBody]:
        """Deletes an allow list.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            ignore_job_checks: Specifies whether to force deletion of the allow list, even if active classification jobs
                are configured to use the list. When you try to delete an allow list, Amazon Macie checks for
                classification jobs that use the list and have a status other than COMPLETE or CANCELLED. By default,
                Macie rejects your request if any jobs meet these criteria. To skip these checks and delete the list,
                set this value to true. To delete the list only if no active jobs are configured to use it, set this
                value to false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/allow-lists/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("ignoreJobChecks", ignore_job_checks)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_allow_list_error_mapper,
            request_options=request_options,
        )

    async def get_allow_list(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAllowListResponse, GetAllowListErrorBody]:
        """Retrieves the settings and status of an allow list.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/allow-lists/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAllowListResponse],
            error_mapper=get_allow_list_error_mapper,
            request_options=request_options,
        )

    async def list_allow_lists(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAllowListsResponse, ListAllowListsErrorBody]:
        """Retrieves a subset of information about all the allow lists for an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/allow-lists"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAllowListsResponse],
            error_mapper=list_allow_lists_error_mapper,
            request_options=request_options,
        )

    async def update_allow_list(
        self,
        id_: str,
        *,
        body: AllowListsRequestUpdateAllowList | AllowListsRequestUpdateAllowListDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAllowListResponse, UpdateAllowListErrorBody]:
        """Updates the settings for an allow list.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/allow-lists/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AllowListsRequestUpdateAllowList | AllowListsRequestUpdateAllowListDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAllowListResponse],
            error_mapper=update_allow_list_error_mapper,
            request_options=request_options,
        )
