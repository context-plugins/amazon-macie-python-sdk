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
from ..errors.get_classification_scope_error import (
    GetClassificationScopeErrorBody,
    get_classification_scope_error_mapper,
)
from ..errors.list_classification_scopes_error import (
    ListClassificationScopesErrorBody,
    list_classification_scopes_error_mapper,
)
from ..errors.update_classification_scope_error import (
    UpdateClassificationScopeErrorBody,
    update_classification_scope_error_mapper,
)
from ..models.classification_scopes_request import ClassificationScopesRequest, ClassificationScopesRequestDict
from ..models.get_classification_scope_response import GetClassificationScopeResponse
from ..models.list_classification_scopes_response import ListClassificationScopesResponse
from ..server.server import Server


class ClassificationScopes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClassificationScopesWithRawResponse(client, server, auth)

    def get_classification_scope(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetClassificationScopeResponse:
        """Retrieves the classification scope settings for an account.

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
        return unwrap(self._with_raw_response.get_classification_scope(id_, request_options=request_options))

    def list_classification_scopes(
        self,
        *,
        name: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListClassificationScopesResponse:
        """Retrieves a subset of information about the classification scope for an account.

        Args:
            name: The name of the classification scope to retrieve the unique identifier for.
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
            self._with_raw_response.list_classification_scopes(
                name=name, next_token=next_token, request_options=request_options
            ),
        )

    def update_classification_scope(
        self,
        id_: str,
        *,
        body: ClassificationScopesRequest | ClassificationScopesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the classification scope settings for an account.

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
            self._with_raw_response.update_classification_scope(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ClassificationScopesWithRawResponse:
        return self._with_raw_response


class AsyncClassificationScopes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClassificationScopesWithRawResponse(client, server, auth)

    async def get_classification_scope(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetClassificationScopeResponse:
        """Retrieves the classification scope settings for an account.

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
        return unwrap(await self._with_raw_response.get_classification_scope(id_, request_options=request_options))

    async def list_classification_scopes(
        self,
        *,
        name: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListClassificationScopesResponse:
        """Retrieves a subset of information about the classification scope for an account.

        Args:
            name: The name of the classification scope to retrieve the unique identifier for.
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
            await self._with_raw_response.list_classification_scopes(
                name=name, next_token=next_token, request_options=request_options
            ),
        )

    async def update_classification_scope(
        self,
        id_: str,
        *,
        body: ClassificationScopesRequest | ClassificationScopesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the classification scope settings for an account.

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
            await self._with_raw_response.update_classification_scope(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncClassificationScopesWithRawResponse:
        return self._with_raw_response


class ClassificationScopesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_classification_scope(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetClassificationScopeResponse, GetClassificationScopeErrorBody]:
        """Retrieves the classification scope settings for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/classification-scopes/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetClassificationScopeResponse],
            error_mapper=get_classification_scope_error_mapper,
            request_options=request_options,
        )

    def list_classification_scopes(
        self,
        *,
        name: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClassificationScopesResponse, ListClassificationScopesErrorBody]:
        """Retrieves a subset of information about the classification scope for an account.

        Args:
            name: The name of the classification scope to retrieve the unique identifier for.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/classification-scopes"),
            query_params=[param[str | None]("name", name), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListClassificationScopesResponse],
            error_mapper=list_classification_scopes_error_mapper,
            request_options=request_options,
        )

    def update_classification_scope(
        self,
        id_: str,
        *,
        body: ClassificationScopesRequest | ClassificationScopesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateClassificationScopeErrorBody]:
        """Updates the classification scope settings for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/classification-scopes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClassificationScopesRequest | ClassificationScopesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_classification_scope_error_mapper,
            request_options=request_options,
        )


class AsyncClassificationScopesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_classification_scope(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetClassificationScopeResponse, GetClassificationScopeErrorBody]:
        """Retrieves the classification scope settings for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/classification-scopes/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetClassificationScopeResponse],
            error_mapper=get_classification_scope_error_mapper,
            request_options=request_options,
        )

    async def list_classification_scopes(
        self,
        *,
        name: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClassificationScopesResponse, ListClassificationScopesErrorBody]:
        """Retrieves a subset of information about the classification scope for an account.

        Args:
            name: The name of the classification scope to retrieve the unique identifier for.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/classification-scopes"),
            query_params=[param[str | None]("name", name), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListClassificationScopesResponse],
            error_mapper=list_classification_scopes_error_mapper,
            request_options=request_options,
        )

    async def update_classification_scope(
        self,
        id_: str,
        *,
        body: ClassificationScopesRequest | ClassificationScopesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateClassificationScopeErrorBody]:
        """Updates the classification scope settings for an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/classification-scopes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClassificationScopesRequest | ClassificationScopesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_classification_scope_error_mapper,
            request_options=request_options,
        )
