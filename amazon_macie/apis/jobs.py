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
from ..errors.create_classification_job_error import (
    CreateClassificationJobErrorBody,
    create_classification_job_error_mapper,
)
from ..errors.describe_classification_job_error import (
    DescribeClassificationJobErrorBody,
    describe_classification_job_error_mapper,
)
from ..errors.list_classification_jobs_error import (
    ListClassificationJobsErrorBody,
    list_classification_jobs_error_mapper,
)
from ..errors.update_classification_job_error import (
    UpdateClassificationJobErrorBody,
    update_classification_job_error_mapper,
)
from ..models.create_classification_job_response import CreateClassificationJobResponse
from ..models.describe_classification_job_response import DescribeClassificationJobResponse
from ..models.jobs_list_request import JobsListRequest, JobsListRequestDict
from ..models.jobs_request import JobsRequest, JobsRequestDict
from ..models.jobs_request_update_classification_job import (
    JobsRequestUpdateClassificationJob,
    JobsRequestUpdateClassificationJobDict,
)
from ..models.list_classification_jobs_response import ListClassificationJobsResponse
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def create_classification_job(
        self, *, body: JobsRequest | JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CreateClassificationJobResponse:
        """Creates and defines the settings for a classification job.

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
        return unwrap(self._with_raw_response.create_classification_job(body=body, request_options=request_options))

    def describe_classification_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeClassificationJobResponse:
        """Retrieves the status and settings for a classification job.

        Args:
            job_id: The unique identifier for the classification job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_classification_job(job_id, request_options=request_options))

    def list_classification_jobs(
        self,
        *,
        body: JobsListRequest | JobsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListClassificationJobsResponse:
        """Retrieves a subset of information about one or more classification jobs.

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
        return unwrap(self._with_raw_response.list_classification_jobs(body=body, request_options=request_options))

    def update_classification_job(
        self,
        job_id: str,
        *,
        body: JobsRequestUpdateClassificationJob | JobsRequestUpdateClassificationJobDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Changes the status of a classification job.

        Args:
            job_id: The unique identifier for the classification job.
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
            self._with_raw_response.update_classification_job(job_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def create_classification_job(
        self,
        *,
        body: JobsRequest | JobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateClassificationJobResponse:
        """Creates and defines the settings for a classification job.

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
            await self._with_raw_response.create_classification_job(body=body, request_options=request_options)
        )

    async def describe_classification_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeClassificationJobResponse:
        """Retrieves the status and settings for a classification job.

        Args:
            job_id: The unique identifier for the classification job.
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
            await self._with_raw_response.describe_classification_job(job_id, request_options=request_options)
        )

    async def list_classification_jobs(
        self,
        *,
        body: JobsListRequest | JobsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListClassificationJobsResponse:
        """Retrieves a subset of information about one or more classification jobs.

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
            await self._with_raw_response.list_classification_jobs(body=body, request_options=request_options)
        )

    async def update_classification_job(
        self,
        job_id: str,
        *,
        body: JobsRequestUpdateClassificationJob | JobsRequestUpdateClassificationJobDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Changes the status of a classification job.

        Args:
            job_id: The unique identifier for the classification job.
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
            await self._with_raw_response.update_classification_job(job_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_classification_job(
        self, *, body: JobsRequest | JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CreateClassificationJobResponse, CreateClassificationJobErrorBody]:
        """Creates and defines the settings for a classification job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsRequest | JobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateClassificationJobResponse],
            error_mapper=create_classification_job_error_mapper,
            request_options=request_options,
        )

    def describe_classification_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeClassificationJobResponse, DescribeClassificationJobErrorBody]:
        """Retrieves the status and settings for a classification job.

        Args:
            job_id: The unique identifier for the classification job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeClassificationJobResponse],
            error_mapper=describe_classification_job_error_mapper,
            request_options=request_options,
        )

    def list_classification_jobs(
        self,
        *,
        body: JobsListRequest | JobsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClassificationJobsResponse, ListClassificationJobsErrorBody]:
        """Retrieves a subset of information about one or more classification jobs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsListRequest | JobsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListClassificationJobsResponse],
            error_mapper=list_classification_jobs_error_mapper,
            request_options=request_options,
        )

    def update_classification_job(
        self,
        job_id: str,
        *,
        body: JobsRequestUpdateClassificationJob | JobsRequestUpdateClassificationJobDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateClassificationJobErrorBody]:
        """Changes the status of a classification job.

        Args:
            job_id: The unique identifier for the classification job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsRequestUpdateClassificationJob | JobsRequestUpdateClassificationJobDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_classification_job_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_classification_job(
        self,
        *,
        body: JobsRequest | JobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateClassificationJobResponse, CreateClassificationJobErrorBody]:
        """Creates and defines the settings for a classification job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsRequest | JobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateClassificationJobResponse],
            error_mapper=create_classification_job_error_mapper,
            request_options=request_options,
        )

    async def describe_classification_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeClassificationJobResponse, DescribeClassificationJobErrorBody]:
        """Retrieves the status and settings for a classification job.

        Args:
            job_id: The unique identifier for the classification job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeClassificationJobResponse],
            error_mapper=describe_classification_job_error_mapper,
            request_options=request_options,
        )

    async def list_classification_jobs(
        self,
        *,
        body: JobsListRequest | JobsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClassificationJobsResponse, ListClassificationJobsErrorBody]:
        """Retrieves a subset of information about one or more classification jobs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsListRequest | JobsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListClassificationJobsResponse],
            error_mapper=list_classification_jobs_error_mapper,
            request_options=request_options,
        )

    async def update_classification_job(
        self,
        job_id: str,
        *,
        body: JobsRequestUpdateClassificationJob | JobsRequestUpdateClassificationJobDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateClassificationJobErrorBody]:
        """Changes the status of a classification job.

        Args:
            job_id: The unique identifier for the classification job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsRequestUpdateClassificationJob | JobsRequestUpdateClassificationJobDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_classification_job_error_mapper,
            request_options=request_options,
        )
