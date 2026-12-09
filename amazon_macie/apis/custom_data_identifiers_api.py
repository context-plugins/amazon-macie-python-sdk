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
from ..errors.batch_get_custom_data_identifiers_error import (
    BatchGetCustomDataIdentifiersErrorBody,
    batch_get_custom_data_identifiers_error_mapper,
)
from ..errors.create_custom_data_identifier_error import (
    CreateCustomDataIdentifierErrorBody,
    create_custom_data_identifier_error_mapper,
)
from ..errors.delete_custom_data_identifier_error import (
    DeleteCustomDataIdentifierErrorBody,
    delete_custom_data_identifier_error_mapper,
)
from ..errors.get_custom_data_identifier_error import (
    GetCustomDataIdentifierErrorBody,
    get_custom_data_identifier_error_mapper,
)
from ..errors.list_custom_data_identifiers_error import (
    ListCustomDataIdentifiersErrorBody,
    list_custom_data_identifiers_error_mapper,
)
from ..errors.test_custom_data_identifier_error import (
    TestCustomDataIdentifierErrorBody,
    test_custom_data_identifier_error_mapper,
)
from ..models.batch_get_custom_data_identifiers_response import BatchGetCustomDataIdentifiersResponse
from ..models.create_custom_data_identifier_response import CreateCustomDataIdentifierResponse
from ..models.custom_data_identifiers_get_request import (
    CustomDataIdentifiersGetRequest,
    CustomDataIdentifiersGetRequestDict,
)
from ..models.custom_data_identifiers_list_request import (
    CustomDataIdentifiersListRequest,
    CustomDataIdentifiersListRequestDict,
)
from ..models.custom_data_identifiers_request import CustomDataIdentifiersRequest, CustomDataIdentifiersRequestDict
from ..models.custom_data_identifiers_test_request import (
    CustomDataIdentifiersTestRequest,
    CustomDataIdentifiersTestRequestDict,
)
from ..models.get_custom_data_identifier_response import GetCustomDataIdentifierResponse
from ..models.list_custom_data_identifiers_response import ListCustomDataIdentifiersResponse
from ..models.test_custom_data_identifier_response import TestCustomDataIdentifierResponse
from ..server.server import Server


class CustomDataIdentifiersApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomDataIdentifiersApiWithRawResponse(client, server, auth)

    def batch_get_custom_data_identifiers(
        self,
        *,
        body: CustomDataIdentifiersGetRequest | CustomDataIdentifiersGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetCustomDataIdentifiersResponse:
        """Retrieves information about one or more custom data identifiers.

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
            self._with_raw_response.batch_get_custom_data_identifiers(body=body, request_options=request_options)
        )

    def create_custom_data_identifier(
        self,
        *,
        body: CustomDataIdentifiersRequest | CustomDataIdentifiersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCustomDataIdentifierResponse:
        """Creates and defines the criteria and other settings for a custom data identifier.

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
        return unwrap(self._with_raw_response.create_custom_data_identifier(body=body, request_options=request_options))

    def delete_custom_data_identifier(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Soft deletes a custom data identifier.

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
        return unwrap(self._with_raw_response.delete_custom_data_identifier(id_, request_options=request_options))

    def get_custom_data_identifier(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCustomDataIdentifierResponse:
        """Retrieves the criteria and other settings for a custom data identifier.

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
        return unwrap(self._with_raw_response.get_custom_data_identifier(id_, request_options=request_options))

    def list_custom_data_identifiers(
        self,
        *,
        body: CustomDataIdentifiersListRequest | CustomDataIdentifiersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCustomDataIdentifiersResponse:
        """Retrieves a subset of information about the custom data identifiers for an account.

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
        return unwrap(self._with_raw_response.list_custom_data_identifiers(body=body, request_options=request_options))

    def test_custom_data_identifier(
        self,
        *,
        body: CustomDataIdentifiersTestRequest | CustomDataIdentifiersTestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TestCustomDataIdentifierResponse:
        """Tests criteria for a custom data identifier.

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
        return unwrap(self._with_raw_response.test_custom_data_identifier(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CustomDataIdentifiersApiWithRawResponse:
        return self._with_raw_response


class AsyncCustomDataIdentifiersApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomDataIdentifiersApiWithRawResponse(client, server, auth)

    async def batch_get_custom_data_identifiers(
        self,
        *,
        body: CustomDataIdentifiersGetRequest | CustomDataIdentifiersGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetCustomDataIdentifiersResponse:
        """Retrieves information about one or more custom data identifiers.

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
            await self._with_raw_response.batch_get_custom_data_identifiers(body=body, request_options=request_options)
        )

    async def create_custom_data_identifier(
        self,
        *,
        body: CustomDataIdentifiersRequest | CustomDataIdentifiersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCustomDataIdentifierResponse:
        """Creates and defines the criteria and other settings for a custom data identifier.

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
            await self._with_raw_response.create_custom_data_identifier(body=body, request_options=request_options)
        )

    async def delete_custom_data_identifier(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Soft deletes a custom data identifier.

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
        return unwrap(await self._with_raw_response.delete_custom_data_identifier(id_, request_options=request_options))

    async def get_custom_data_identifier(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCustomDataIdentifierResponse:
        """Retrieves the criteria and other settings for a custom data identifier.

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
        return unwrap(await self._with_raw_response.get_custom_data_identifier(id_, request_options=request_options))

    async def list_custom_data_identifiers(
        self,
        *,
        body: CustomDataIdentifiersListRequest | CustomDataIdentifiersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCustomDataIdentifiersResponse:
        """Retrieves a subset of information about the custom data identifiers for an account.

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
            await self._with_raw_response.list_custom_data_identifiers(body=body, request_options=request_options)
        )

    async def test_custom_data_identifier(
        self,
        *,
        body: CustomDataIdentifiersTestRequest | CustomDataIdentifiersTestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TestCustomDataIdentifierResponse:
        """Tests criteria for a custom data identifier.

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
            await self._with_raw_response.test_custom_data_identifier(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCustomDataIdentifiersApiWithRawResponse:
        return self._with_raw_response


class CustomDataIdentifiersApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_custom_data_identifiers(
        self,
        *,
        body: CustomDataIdentifiersGetRequest | CustomDataIdentifiersGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetCustomDataIdentifiersResponse, BatchGetCustomDataIdentifiersErrorBody]:
        """Retrieves information about one or more custom data identifiers.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-data-identifiers/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataIdentifiersGetRequest | CustomDataIdentifiersGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetCustomDataIdentifiersResponse],
            error_mapper=batch_get_custom_data_identifiers_error_mapper,
            request_options=request_options,
        )

    def create_custom_data_identifier(
        self,
        *,
        body: CustomDataIdentifiersRequest | CustomDataIdentifiersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomDataIdentifierResponse, CreateCustomDataIdentifierErrorBody]:
        """Creates and defines the criteria and other settings for a custom data identifier.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-data-identifiers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataIdentifiersRequest | CustomDataIdentifiersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCustomDataIdentifierResponse],
            error_mapper=create_custom_data_identifier_error_mapper,
            request_options=request_options,
        )

    def delete_custom_data_identifier(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomDataIdentifierErrorBody]:
        """Soft deletes a custom data identifier.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/custom-data-identifiers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_custom_data_identifier_error_mapper,
            request_options=request_options,
        )

    def get_custom_data_identifier(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomDataIdentifierResponse, GetCustomDataIdentifierErrorBody]:
        """Retrieves the criteria and other settings for a custom data identifier.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-data-identifiers/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCustomDataIdentifierResponse],
            error_mapper=get_custom_data_identifier_error_mapper,
            request_options=request_options,
        )

    def list_custom_data_identifiers(
        self,
        *,
        body: CustomDataIdentifiersListRequest | CustomDataIdentifiersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomDataIdentifiersResponse, ListCustomDataIdentifiersErrorBody]:
        """Retrieves a subset of information about the custom data identifiers for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-data-identifiers/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataIdentifiersListRequest | CustomDataIdentifiersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCustomDataIdentifiersResponse],
            error_mapper=list_custom_data_identifiers_error_mapper,
            request_options=request_options,
        )

    def test_custom_data_identifier(
        self,
        *,
        body: CustomDataIdentifiersTestRequest | CustomDataIdentifiersTestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TestCustomDataIdentifierResponse, TestCustomDataIdentifierErrorBody]:
        """Tests criteria for a custom data identifier.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-data-identifiers/test"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataIdentifiersTestRequest | CustomDataIdentifiersTestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TestCustomDataIdentifierResponse],
            error_mapper=test_custom_data_identifier_error_mapper,
            request_options=request_options,
        )


class AsyncCustomDataIdentifiersApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_custom_data_identifiers(
        self,
        *,
        body: CustomDataIdentifiersGetRequest | CustomDataIdentifiersGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetCustomDataIdentifiersResponse, BatchGetCustomDataIdentifiersErrorBody]:
        """Retrieves information about one or more custom data identifiers.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-data-identifiers/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataIdentifiersGetRequest | CustomDataIdentifiersGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetCustomDataIdentifiersResponse],
            error_mapper=batch_get_custom_data_identifiers_error_mapper,
            request_options=request_options,
        )

    async def create_custom_data_identifier(
        self,
        *,
        body: CustomDataIdentifiersRequest | CustomDataIdentifiersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomDataIdentifierResponse, CreateCustomDataIdentifierErrorBody]:
        """Creates and defines the criteria and other settings for a custom data identifier.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-data-identifiers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataIdentifiersRequest | CustomDataIdentifiersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCustomDataIdentifierResponse],
            error_mapper=create_custom_data_identifier_error_mapper,
            request_options=request_options,
        )

    async def delete_custom_data_identifier(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomDataIdentifierErrorBody]:
        """Soft deletes a custom data identifier.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/custom-data-identifiers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_custom_data_identifier_error_mapper,
            request_options=request_options,
        )

    async def get_custom_data_identifier(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomDataIdentifierResponse, GetCustomDataIdentifierErrorBody]:
        """Retrieves the criteria and other settings for a custom data identifier.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-data-identifiers/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCustomDataIdentifierResponse],
            error_mapper=get_custom_data_identifier_error_mapper,
            request_options=request_options,
        )

    async def list_custom_data_identifiers(
        self,
        *,
        body: CustomDataIdentifiersListRequest | CustomDataIdentifiersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomDataIdentifiersResponse, ListCustomDataIdentifiersErrorBody]:
        """Retrieves a subset of information about the custom data identifiers for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-data-identifiers/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataIdentifiersListRequest | CustomDataIdentifiersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCustomDataIdentifiersResponse],
            error_mapper=list_custom_data_identifiers_error_mapper,
            request_options=request_options,
        )

    async def test_custom_data_identifier(
        self,
        *,
        body: CustomDataIdentifiersTestRequest | CustomDataIdentifiersTestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TestCustomDataIdentifierResponse, TestCustomDataIdentifierErrorBody]:
        """Tests criteria for a custom data identifier.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-data-identifiers/test"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataIdentifiersTestRequest | CustomDataIdentifiersTestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TestCustomDataIdentifierResponse],
            error_mapper=test_custom_data_identifier_error_mapper,
            request_options=request_options,
        )
