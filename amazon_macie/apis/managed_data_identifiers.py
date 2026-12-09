from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.list_managed_data_identifiers_response import ListManagedDataIdentifiersResponse
from ..models.managed_data_identifiers_list_request import (
    ManagedDataIdentifiersListRequest,
    ManagedDataIdentifiersListRequestDict,
)
from ..server.server import Server


class ManagedDataIdentifiers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ManagedDataIdentifiersWithRawResponse(client, server, auth)

    def list_managed_data_identifiers(
        self,
        *,
        body: ManagedDataIdentifiersListRequest | ManagedDataIdentifiersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListManagedDataIdentifiersResponse:
        """Retrieves information about all the managed data identifiers that Amazon Macie currently provides.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_managed_data_identifiers(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ManagedDataIdentifiersWithRawResponse:
        return self._with_raw_response


class AsyncManagedDataIdentifiers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncManagedDataIdentifiersWithRawResponse(client, server, auth)

    async def list_managed_data_identifiers(
        self,
        *,
        body: ManagedDataIdentifiersListRequest | ManagedDataIdentifiersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListManagedDataIdentifiersResponse:
        """Retrieves information about all the managed data identifiers that Amazon Macie currently provides.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_managed_data_identifiers(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncManagedDataIdentifiersWithRawResponse:
        return self._with_raw_response


class ManagedDataIdentifiersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_managed_data_identifiers(
        self,
        *,
        body: ManagedDataIdentifiersListRequest | ManagedDataIdentifiersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListManagedDataIdentifiersResponse, RawError]:
        """Retrieves information about all the managed data identifiers that Amazon Macie currently provides.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/managed-data-identifiers/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ManagedDataIdentifiersListRequest | ManagedDataIdentifiersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListManagedDataIdentifiersResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncManagedDataIdentifiersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_managed_data_identifiers(
        self,
        *,
        body: ManagedDataIdentifiersListRequest | ManagedDataIdentifiersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListManagedDataIdentifiersResponse, RawError]:
        """Retrieves information about all the managed data identifiers that Amazon Macie currently provides.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/managed-data-identifiers/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ManagedDataIdentifiersListRequest | ManagedDataIdentifiersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListManagedDataIdentifiersResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
