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
from ..errors.get_usage_statistics_error import GetUsageStatisticsErrorBody, get_usage_statistics_error_mapper
from ..errors.get_usage_totals_error import GetUsageTotalsErrorBody, get_usage_totals_error_mapper
from ..models.get_usage_statistics_response import GetUsageStatisticsResponse
from ..models.get_usage_totals_response import GetUsageTotalsResponse
from ..models.usage_statistics_request import UsageStatisticsRequest, UsageStatisticsRequestDict
from ..server.server import Server


class Usage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UsageWithRawResponse(client, server, auth)

    def get_usage_statistics(
        self,
        *,
        body: UsageStatisticsRequest | UsageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetUsageStatisticsResponse:
        """Retrieves (queries) quotas and aggregated usage data for one or more accounts.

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
        return unwrap(self._with_raw_response.get_usage_statistics(body=body, request_options=request_options))

    def get_usage_totals(
        self, *, time_range: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetUsageTotalsResponse:
        """Retrieves (queries) aggregated usage data for an account.

        Args:
            time_range: The inclusive time period to retrieve the data for. Valid values are: MONTH_TO_DATE, for the
                current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days. If you don't specify a
                value for this parameter, Amazon Macie provides aggregated usage data for the preceding 30 days.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_usage_totals(time_range=time_range, request_options=request_options))

    @property
    def with_raw_response(self) -> UsageWithRawResponse:
        return self._with_raw_response


class AsyncUsage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUsageWithRawResponse(client, server, auth)

    async def get_usage_statistics(
        self,
        *,
        body: UsageStatisticsRequest | UsageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetUsageStatisticsResponse:
        """Retrieves (queries) quotas and aggregated usage data for one or more accounts.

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
        return unwrap(await self._with_raw_response.get_usage_statistics(body=body, request_options=request_options))

    async def get_usage_totals(
        self, *, time_range: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetUsageTotalsResponse:
        """Retrieves (queries) aggregated usage data for an account.

        Args:
            time_range: The inclusive time period to retrieve the data for. Valid values are: MONTH_TO_DATE, for the
                current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days. If you don't specify a
                value for this parameter, Amazon Macie provides aggregated usage data for the preceding 30 days.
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
            await self._with_raw_response.get_usage_totals(time_range=time_range, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUsageWithRawResponse:
        return self._with_raw_response


class UsageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_usage_statistics(
        self,
        *,
        body: UsageStatisticsRequest | UsageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUsageStatisticsResponse, GetUsageStatisticsErrorBody]:
        """Retrieves (queries) quotas and aggregated usage data for one or more accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/usage/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageStatisticsRequest | UsageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUsageStatisticsResponse],
            error_mapper=get_usage_statistics_error_mapper,
            request_options=request_options,
        )

    def get_usage_totals(
        self, *, time_range: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetUsageTotalsResponse, GetUsageTotalsErrorBody]:
        """Retrieves (queries) aggregated usage data for an account.

        Args:
            time_range: The inclusive time period to retrieve the data for. Valid values are: MONTH_TO_DATE, for the
                current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days. If you don't specify a
                value for this parameter, Amazon Macie provides aggregated usage data for the preceding 30 days.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usage"),
            query_params=[param[str | None]("timeRange", time_range)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUsageTotalsResponse],
            error_mapper=get_usage_totals_error_mapper,
            request_options=request_options,
        )


class AsyncUsageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_usage_statistics(
        self,
        *,
        body: UsageStatisticsRequest | UsageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUsageStatisticsResponse, GetUsageStatisticsErrorBody]:
        """Retrieves (queries) quotas and aggregated usage data for one or more accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/usage/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageStatisticsRequest | UsageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUsageStatisticsResponse],
            error_mapper=get_usage_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_usage_totals(
        self, *, time_range: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetUsageTotalsResponse, GetUsageTotalsErrorBody]:
        """Retrieves (queries) aggregated usage data for an account.

        Args:
            time_range: The inclusive time period to retrieve the data for. Valid values are: MONTH_TO_DATE, for the
                current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days. If you don't specify a
                value for this parameter, Amazon Macie provides aggregated usage data for the preceding 30 days.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usage"),
            query_params=[param[str | None]("timeRange", time_range)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUsageTotalsResponse],
            error_mapper=get_usage_totals_error_mapper,
            request_options=request_options,
        )
