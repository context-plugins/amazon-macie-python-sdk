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
from ..errors.create_sample_findings_error import CreateSampleFindingsErrorBody, create_sample_findings_error_mapper
from ..errors.get_finding_statistics_error import GetFindingStatisticsErrorBody, get_finding_statistics_error_mapper
from ..errors.get_findings_error import GetFindingsErrorBody, get_findings_error_mapper
from ..errors.get_sensitive_data_occurrences_availability_error import (
    GetSensitiveDataOccurrencesAvailabilityErrorBody,
    get_sensitive_data_occurrences_availability_error_mapper,
)
from ..errors.get_sensitive_data_occurrences_error import (
    GetSensitiveDataOccurrencesErrorBody,
    get_sensitive_data_occurrences_error_mapper,
)
from ..errors.list_findings_error import ListFindingsErrorBody, list_findings_error_mapper
from ..models.findings_describe_request import FindingsDescribeRequest, FindingsDescribeRequestDict
from ..models.findings_request import FindingsRequest, FindingsRequestDict
from ..models.findings_sample_request import FindingsSampleRequest, FindingsSampleRequestDict
from ..models.findings_statistics_request import FindingsStatisticsRequest, FindingsStatisticsRequestDict
from ..models.get_finding_statistics_response import GetFindingStatisticsResponse
from ..models.get_findings_response import GetFindingsResponse
from ..models.get_sensitive_data_occurrences_availability_response import (
    GetSensitiveDataOccurrencesAvailabilityResponse,
)
from ..models.get_sensitive_data_occurrences_response import GetSensitiveDataOccurrencesResponse
from ..models.list_findings_response import ListFindingsResponse
from ..server.server import Server


class Findings:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FindingsWithRawResponse(client, server, auth)

    def create_sample_findings(
        self,
        *,
        body: FindingsSampleRequest | FindingsSampleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates sample findings.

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
        return unwrap(self._with_raw_response.create_sample_findings(body=body, request_options=request_options))

    def get_finding_statistics(
        self,
        *,
        body: FindingsStatisticsRequest | FindingsStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingStatisticsResponse:
        """Retrieves (queries) aggregated statistical data about findings.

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
        return unwrap(self._with_raw_response.get_finding_statistics(body=body, request_options=request_options))

    def get_findings(
        self,
        *,
        body: FindingsDescribeRequest | FindingsDescribeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingsResponse:
        """Retrieves the details of one or more findings.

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
        return unwrap(self._with_raw_response.get_findings(body=body, request_options=request_options))

    def get_sensitive_data_occurrences(
        self, finding_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSensitiveDataOccurrencesResponse:
        """Retrieves occurrences of sensitive data reported by a finding.

        Args:
            finding_id: The unique identifier for the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnprocessableEntityException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                UnprocessableEntityException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_sensitive_data_occurrences(finding_id, request_options=request_options)
        )

    def get_sensitive_data_occurrences_availability(
        self, finding_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSensitiveDataOccurrencesAvailabilityResponse:
        """Checks whether occurrences of sensitive data can be retrieved for a finding.

        Args:
            finding_id: The unique identifier for the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_sensitive_data_occurrences_availability(
                finding_id, request_options=request_options
            ),
        )

    def list_findings(
        self,
        *,
        body: FindingsRequest | FindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFindingsResponse:
        """Retrieves a subset of information about one or more findings.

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
        return unwrap(self._with_raw_response.list_findings(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FindingsWithRawResponse:
        return self._with_raw_response


class AsyncFindings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFindingsWithRawResponse(client, server, auth)

    async def create_sample_findings(
        self,
        *,
        body: FindingsSampleRequest | FindingsSampleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates sample findings.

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
        return unwrap(await self._with_raw_response.create_sample_findings(body=body, request_options=request_options))

    async def get_finding_statistics(
        self,
        *,
        body: FindingsStatisticsRequest | FindingsStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingStatisticsResponse:
        """Retrieves (queries) aggregated statistical data about findings.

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
        return unwrap(await self._with_raw_response.get_finding_statistics(body=body, request_options=request_options))

    async def get_findings(
        self,
        *,
        body: FindingsDescribeRequest | FindingsDescribeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingsResponse:
        """Retrieves the details of one or more findings.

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
        return unwrap(await self._with_raw_response.get_findings(body=body, request_options=request_options))

    async def get_sensitive_data_occurrences(
        self, finding_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSensitiveDataOccurrencesResponse:
        """Retrieves occurrences of sensitive data reported by a finding.

        Args:
            finding_id: The unique identifier for the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException UnprocessableEntityException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                UnprocessableEntityException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_sensitive_data_occurrences(finding_id, request_options=request_options)
        )

    async def get_sensitive_data_occurrences_availability(
        self, finding_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSensitiveDataOccurrencesAvailabilityResponse:
        """Checks whether occurrences of sensitive data can be retrieved for a finding.

        Args:
            finding_id: The unique identifier for the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_sensitive_data_occurrences_availability(
                finding_id, request_options=request_options
            ),
        )

    async def list_findings(
        self,
        *,
        body: FindingsRequest | FindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFindingsResponse:
        """Retrieves a subset of information about one or more findings.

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
        return unwrap(await self._with_raw_response.list_findings(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFindingsWithRawResponse:
        return self._with_raw_response


class FindingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_sample_findings(
        self,
        *,
        body: FindingsSampleRequest | FindingsSampleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateSampleFindingsErrorBody]:
        """Creates sample findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/sample"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsSampleRequest | FindingsSampleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_sample_findings_error_mapper,
            request_options=request_options,
        )

    def get_finding_statistics(
        self,
        *,
        body: FindingsStatisticsRequest | FindingsStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingStatisticsResponse, GetFindingStatisticsErrorBody]:
        """Retrieves (queries) aggregated statistical data about findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsStatisticsRequest | FindingsStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingStatisticsResponse],
            error_mapper=get_finding_statistics_error_mapper,
            request_options=request_options,
        )

    def get_findings(
        self,
        *,
        body: FindingsDescribeRequest | FindingsDescribeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsResponse, GetFindingsErrorBody]:
        """Retrieves the details of one or more findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/describe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsDescribeRequest | FindingsDescribeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsResponse],
            error_mapper=get_findings_error_mapper,
            request_options=request_options,
        )

    def get_sensitive_data_occurrences(
        self, finding_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSensitiveDataOccurrencesResponse, GetSensitiveDataOccurrencesErrorBody]:
        """Retrieves occurrences of sensitive data reported by a finding.

        Args:
            finding_id: The unique identifier for the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findings/{findingId}/reveal"),
            path_params=[param[str]("findingId", finding_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSensitiveDataOccurrencesResponse],
            error_mapper=get_sensitive_data_occurrences_error_mapper,
            request_options=request_options,
        )

    def get_sensitive_data_occurrences_availability(
        self, finding_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSensitiveDataOccurrencesAvailabilityResponse, GetSensitiveDataOccurrencesAvailabilityErrorBody]:
        """Checks whether occurrences of sensitive data can be retrieved for a finding.

        Args:
            finding_id: The unique identifier for the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findings/{findingId}/reveal/availability"),
            path_params=[param[str]("findingId", finding_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSensitiveDataOccurrencesAvailabilityResponse],
            error_mapper=get_sensitive_data_occurrences_availability_error_mapper,
            request_options=request_options,
        )

    def list_findings(
        self,
        *,
        body: FindingsRequest | FindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]:
        """Retrieves a subset of information about one or more findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsRequest | FindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFindingsResponse],
            error_mapper=list_findings_error_mapper,
            request_options=request_options,
        )


class AsyncFindingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_sample_findings(
        self,
        *,
        body: FindingsSampleRequest | FindingsSampleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateSampleFindingsErrorBody]:
        """Creates sample findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/sample"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsSampleRequest | FindingsSampleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_sample_findings_error_mapper,
            request_options=request_options,
        )

    async def get_finding_statistics(
        self,
        *,
        body: FindingsStatisticsRequest | FindingsStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingStatisticsResponse, GetFindingStatisticsErrorBody]:
        """Retrieves (queries) aggregated statistical data about findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsStatisticsRequest | FindingsStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingStatisticsResponse],
            error_mapper=get_finding_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_findings(
        self,
        *,
        body: FindingsDescribeRequest | FindingsDescribeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsResponse, GetFindingsErrorBody]:
        """Retrieves the details of one or more findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/describe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsDescribeRequest | FindingsDescribeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsResponse],
            error_mapper=get_findings_error_mapper,
            request_options=request_options,
        )

    async def get_sensitive_data_occurrences(
        self, finding_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSensitiveDataOccurrencesResponse, GetSensitiveDataOccurrencesErrorBody]:
        """Retrieves occurrences of sensitive data reported by a finding.

        Args:
            finding_id: The unique identifier for the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findings/{findingId}/reveal"),
            path_params=[param[str]("findingId", finding_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSensitiveDataOccurrencesResponse],
            error_mapper=get_sensitive_data_occurrences_error_mapper,
            request_options=request_options,
        )

    async def get_sensitive_data_occurrences_availability(
        self, finding_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSensitiveDataOccurrencesAvailabilityResponse, GetSensitiveDataOccurrencesAvailabilityErrorBody]:
        """Checks whether occurrences of sensitive data can be retrieved for a finding.

        Args:
            finding_id: The unique identifier for the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/findings/{findingId}/reveal/availability"),
            path_params=[param[str]("findingId", finding_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSensitiveDataOccurrencesAvailabilityResponse],
            error_mapper=get_sensitive_data_occurrences_availability_error_mapper,
            request_options=request_options,
        )

    async def list_findings(
        self,
        *,
        body: FindingsRequest | FindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]:
        """Retrieves a subset of information about one or more findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsRequest | FindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFindingsResponse],
            error_mapper=list_findings_error_mapper,
            request_options=request_options,
        )
