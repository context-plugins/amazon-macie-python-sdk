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
from ..errors.accept_invitation_error import AcceptInvitationErrorBody, accept_invitation_error_mapper
from ..errors.create_invitations_error import CreateInvitationsErrorBody, create_invitations_error_mapper
from ..errors.decline_invitations_error import DeclineInvitationsErrorBody, decline_invitations_error_mapper
from ..errors.delete_invitations_error import DeleteInvitationsErrorBody, delete_invitations_error_mapper
from ..errors.get_invitations_count_error import GetInvitationsCountErrorBody, get_invitations_count_error_mapper
from ..errors.list_invitations_error import ListInvitationsErrorBody, list_invitations_error_mapper
from ..models.create_invitations_response import CreateInvitationsResponse
from ..models.decline_invitations_response import DeclineInvitationsResponse
from ..models.delete_invitations_response import DeleteInvitationsResponse
from ..models.get_invitations_count_response import GetInvitationsCountResponse
from ..models.invitations_accept_request import InvitationsAcceptRequest, InvitationsAcceptRequestDict
from ..models.invitations_decline_request import InvitationsDeclineRequest, InvitationsDeclineRequestDict
from ..models.invitations_delete_request import InvitationsDeleteRequest, InvitationsDeleteRequestDict
from ..models.invitations_request import InvitationsRequest, InvitationsRequestDict
from ..models.list_invitations_response import ListInvitationsResponse
from ..server.server import Server


class Invitations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InvitationsWithRawResponse(client, server, auth)

    def accept_invitation(
        self,
        *,
        body: InvitationsAcceptRequest | InvitationsAcceptRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts an Amazon Macie membership invitation that was received from a specific account.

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
        return unwrap(self._with_raw_response.accept_invitation(body=body, request_options=request_options))

    def create_invitations(
        self,
        *,
        body: InvitationsRequest | InvitationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateInvitationsResponse:
        """Sends an Amazon Macie membership invitation to one or more accounts.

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
        return unwrap(self._with_raw_response.create_invitations(body=body, request_options=request_options))

    def decline_invitations(
        self,
        *,
        body: InvitationsDeclineRequest | InvitationsDeclineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeclineInvitationsResponse:
        """Declines Amazon Macie membership invitations that were received from specific accounts.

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
        return unwrap(self._with_raw_response.decline_invitations(body=body, request_options=request_options))

    def delete_invitations(
        self,
        *,
        body: InvitationsDeleteRequest | InvitationsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteInvitationsResponse:
        """Deletes Amazon Macie membership invitations that were received from specific accounts.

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
        return unwrap(self._with_raw_response.delete_invitations(body=body, request_options=request_options))

    def get_invitations_count(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInvitationsCountResponse:
        """Retrieves the count of Amazon Macie membership invitations that were received by an account.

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
        return unwrap(self._with_raw_response.get_invitations_count(request_options=request_options))

    def list_invitations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInvitationsResponse:
        """Retrieves information about Amazon Macie membership invitations that were received by an account.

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
            self._with_raw_response.list_invitations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> InvitationsWithRawResponse:
        return self._with_raw_response


class AsyncInvitations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInvitationsWithRawResponse(client, server, auth)

    async def accept_invitation(
        self,
        *,
        body: InvitationsAcceptRequest | InvitationsAcceptRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts an Amazon Macie membership invitation that was received from a specific account.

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
        return unwrap(await self._with_raw_response.accept_invitation(body=body, request_options=request_options))

    async def create_invitations(
        self,
        *,
        body: InvitationsRequest | InvitationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateInvitationsResponse:
        """Sends an Amazon Macie membership invitation to one or more accounts.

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
        return unwrap(await self._with_raw_response.create_invitations(body=body, request_options=request_options))

    async def decline_invitations(
        self,
        *,
        body: InvitationsDeclineRequest | InvitationsDeclineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeclineInvitationsResponse:
        """Declines Amazon Macie membership invitations that were received from specific accounts.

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
        return unwrap(await self._with_raw_response.decline_invitations(body=body, request_options=request_options))

    async def delete_invitations(
        self,
        *,
        body: InvitationsDeleteRequest | InvitationsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteInvitationsResponse:
        """Deletes Amazon Macie membership invitations that were received from specific accounts.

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
        return unwrap(await self._with_raw_response.delete_invitations(body=body, request_options=request_options))

    async def get_invitations_count(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInvitationsCountResponse:
        """Retrieves the count of Amazon Macie membership invitations that were received by an account.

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
        return unwrap(await self._with_raw_response.get_invitations_count(request_options=request_options))

    async def list_invitations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInvitationsResponse:
        """Retrieves information about Amazon Macie membership invitations that were received by an account.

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
            await self._with_raw_response.list_invitations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInvitationsWithRawResponse:
        return self._with_raw_response


class InvitationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_invitation(
        self,
        *,
        body: InvitationsAcceptRequest | InvitationsAcceptRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptInvitationErrorBody]:
        """Accepts an Amazon Macie membership invitation that was received from a specific account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations/accept"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsAcceptRequest | InvitationsAcceptRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=accept_invitation_error_mapper,
            request_options=request_options,
        )

    def create_invitations(
        self,
        *,
        body: InvitationsRequest | InvitationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInvitationsResponse, CreateInvitationsErrorBody]:
        """Sends an Amazon Macie membership invitation to one or more accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsRequest | InvitationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateInvitationsResponse],
            error_mapper=create_invitations_error_mapper,
            request_options=request_options,
        )

    def decline_invitations(
        self,
        *,
        body: InvitationsDeclineRequest | InvitationsDeclineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeclineInvitationsResponse, DeclineInvitationsErrorBody]:
        """Declines Amazon Macie membership invitations that were received from specific accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations/decline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsDeclineRequest | InvitationsDeclineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeclineInvitationsResponse],
            error_mapper=decline_invitations_error_mapper,
            request_options=request_options,
        )

    def delete_invitations(
        self,
        *,
        body: InvitationsDeleteRequest | InvitationsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteInvitationsResponse, DeleteInvitationsErrorBody]:
        """Deletes Amazon Macie membership invitations that were received from specific accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsDeleteRequest | InvitationsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteInvitationsResponse],
            error_mapper=delete_invitations_error_mapper,
            request_options=request_options,
        )

    def get_invitations_count(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInvitationsCountResponse, GetInvitationsCountErrorBody]:
        """Retrieves the count of Amazon Macie membership invitations that were received by an account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/invitations/count"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInvitationsCountResponse],
            error_mapper=get_invitations_count_error_mapper,
            request_options=request_options,
        )

    def list_invitations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]:
        """Retrieves information about Amazon Macie membership invitations that were received by an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/invitations"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInvitationsResponse],
            error_mapper=list_invitations_error_mapper,
            request_options=request_options,
        )


class AsyncInvitationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_invitation(
        self,
        *,
        body: InvitationsAcceptRequest | InvitationsAcceptRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptInvitationErrorBody]:
        """Accepts an Amazon Macie membership invitation that was received from a specific account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations/accept"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsAcceptRequest | InvitationsAcceptRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=accept_invitation_error_mapper,
            request_options=request_options,
        )

    async def create_invitations(
        self,
        *,
        body: InvitationsRequest | InvitationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInvitationsResponse, CreateInvitationsErrorBody]:
        """Sends an Amazon Macie membership invitation to one or more accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsRequest | InvitationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateInvitationsResponse],
            error_mapper=create_invitations_error_mapper,
            request_options=request_options,
        )

    async def decline_invitations(
        self,
        *,
        body: InvitationsDeclineRequest | InvitationsDeclineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeclineInvitationsResponse, DeclineInvitationsErrorBody]:
        """Declines Amazon Macie membership invitations that were received from specific accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations/decline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsDeclineRequest | InvitationsDeclineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeclineInvitationsResponse],
            error_mapper=decline_invitations_error_mapper,
            request_options=request_options,
        )

    async def delete_invitations(
        self,
        *,
        body: InvitationsDeleteRequest | InvitationsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteInvitationsResponse, DeleteInvitationsErrorBody]:
        """Deletes Amazon Macie membership invitations that were received from specific accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitations/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationsDeleteRequest | InvitationsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteInvitationsResponse],
            error_mapper=delete_invitations_error_mapper,
            request_options=request_options,
        )

    async def get_invitations_count(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInvitationsCountResponse, GetInvitationsCountErrorBody]:
        """Retrieves the count of Amazon Macie membership invitations that were received by an account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/invitations/count"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInvitationsCountResponse],
            error_mapper=get_invitations_count_error_mapper,
            request_options=request_options,
        )

    async def list_invitations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]:
        """Retrieves information about Amazon Macie membership invitations that were received by an account.

        Args:
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/invitations"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInvitationsResponse],
            error_mapper=list_invitations_error_mapper,
            request_options=request_options,
        )
