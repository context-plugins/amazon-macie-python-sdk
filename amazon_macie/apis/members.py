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
from ..errors.create_member_error import CreateMemberErrorBody, create_member_error_mapper
from ..errors.delete_member_error import DeleteMemberErrorBody, delete_member_error_mapper
from ..errors.disassociate_member_error import DisassociateMemberErrorBody, disassociate_member_error_mapper
from ..errors.get_member_error import GetMemberErrorBody, get_member_error_mapper
from ..errors.list_members_error import ListMembersErrorBody, list_members_error_mapper
from ..models.create_member_response import CreateMemberResponse
from ..models.get_member_response import GetMemberResponse
from ..models.list_members_response import ListMembersResponse
from ..models.members_request import MembersRequest, MembersRequestDict
from ..server.server import Server


class Members:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MembersWithRawResponse(client, server, auth)

    def create_member(
        self,
        *,
        body: MembersRequest | MembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMemberResponse:
        """Associates an account with an Amazon Macie administrator account.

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
        return unwrap(self._with_raw_response.create_member(body=body, request_options=request_options))

    def delete_member(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes the association between an Amazon Macie administrator account and an account.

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
        return unwrap(self._with_raw_response.delete_member(id_, request_options=request_options))

    def disassociate_member(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Disassociates an Amazon Macie administrator account from a member account.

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
        return unwrap(self._with_raw_response.disassociate_member(id_, request_options=request_options))

    def get_member(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMemberResponse:
        """Retrieves information about an account that's associated with an Amazon Macie administrator account.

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
        return unwrap(self._with_raw_response.get_member(id_, request_options=request_options))

    def list_members(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """Retrieves information about the accounts that are associated with an Amazon Macie administrator account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            only_associated: Specifies which accounts to include in the response, based on the status of an account's
                relationship with the administrator account. By default, the response includes only current member
                accounts. To include all accounts, set this value to false.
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
            self._with_raw_response.list_members(
                max_results=max_results,
                next_token=next_token,
                only_associated=only_associated,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> MembersWithRawResponse:
        return self._with_raw_response


class AsyncMembers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMembersWithRawResponse(client, server, auth)

    async def create_member(
        self,
        *,
        body: MembersRequest | MembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMemberResponse:
        """Associates an account with an Amazon Macie administrator account.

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
        return unwrap(await self._with_raw_response.create_member(body=body, request_options=request_options))

    async def delete_member(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the association between an Amazon Macie administrator account and an account.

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
        return unwrap(await self._with_raw_response.delete_member(id_, request_options=request_options))

    async def disassociate_member(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates an Amazon Macie administrator account from a member account.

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
        return unwrap(await self._with_raw_response.disassociate_member(id_, request_options=request_options))

    async def get_member(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMemberResponse:
        """Retrieves information about an account that's associated with an Amazon Macie administrator account.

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
        return unwrap(await self._with_raw_response.get_member(id_, request_options=request_options))

    async def list_members(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """Retrieves information about the accounts that are associated with an Amazon Macie administrator account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            only_associated: Specifies which accounts to include in the response, based on the status of an account's
                relationship with the administrator account. By default, the response includes only current member
                accounts. To include all accounts, set this value to false.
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
            await self._with_raw_response.list_members(
                max_results=max_results,
                next_token=next_token,
                only_associated=only_associated,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMembersWithRawResponse:
        return self._with_raw_response


class MembersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_member(
        self,
        *,
        body: MembersRequest | MembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMemberResponse, CreateMemberErrorBody]:
        """Associates an account with an Amazon Macie administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersRequest | MembersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMemberResponse],
            error_mapper=create_member_error_mapper,
            request_options=request_options,
        )

    def delete_member(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMemberErrorBody]:
        """Deletes the association between an Amazon Macie administrator account and an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/members/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_member_error_mapper,
            request_options=request_options,
        )

    def disassociate_member(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateMemberErrorBody]:
        """Disassociates an Amazon Macie administrator account from a member account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/disassociate/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_error_mapper,
            request_options=request_options,
        )

    def get_member(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMemberResponse, GetMemberErrorBody]:
        """Retrieves information about an account that's associated with an Amazon Macie administrator account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/members/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMemberResponse],
            error_mapper=get_member_error_mapper,
            request_options=request_options,
        )

    def list_members(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembersErrorBody]:
        """Retrieves information about the accounts that are associated with an Amazon Macie administrator account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            only_associated: Specifies which accounts to include in the response, based on the status of an account's
                relationship with the administrator account. By default, the response includes only current member
                accounts. To include all accounts, set this value to false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/members"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("onlyAssociated", only_associated),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMembersResponse],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )


class AsyncMembersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_member(
        self,
        *,
        body: MembersRequest | MembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMemberResponse, CreateMemberErrorBody]:
        """Associates an account with an Amazon Macie administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersRequest | MembersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMemberResponse],
            error_mapper=create_member_error_mapper,
            request_options=request_options,
        )

    async def delete_member(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMemberErrorBody]:
        """Deletes the association between an Amazon Macie administrator account and an account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/members/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_member_error_mapper,
            request_options=request_options,
        )

    async def disassociate_member(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateMemberErrorBody]:
        """Disassociates an Amazon Macie administrator account from a member account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/disassociate/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_member_error_mapper,
            request_options=request_options,
        )

    async def get_member(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMemberResponse, GetMemberErrorBody]:
        """Retrieves information about an account that's associated with an Amazon Macie administrator account.

        Args:
            id_: The unique identifier for the Amazon Macie resource that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/members/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMemberResponse],
            error_mapper=get_member_error_mapper,
            request_options=request_options,
        )

    async def list_members(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembersErrorBody]:
        """Retrieves information about the accounts that are associated with an Amazon Macie administrator account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            only_associated: Specifies which accounts to include in the response, based on the status of an account's
                relationship with the administrator account. By default, the response includes only current member
                accounts. To include all accounts, set this value to false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/members"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("onlyAssociated", only_associated),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMembersResponse],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )
