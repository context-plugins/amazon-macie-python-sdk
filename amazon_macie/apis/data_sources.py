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
from ..errors.describe_buckets_error import DescribeBucketsErrorBody, describe_buckets_error_mapper
from ..errors.get_bucket_statistics_error import GetBucketStatisticsErrorBody, get_bucket_statistics_error_mapper
from ..errors.search_resources_error import SearchResourcesErrorBody, search_resources_error_mapper
from ..models.datasources_s3_request import DatasourcesS3Request, DatasourcesS3RequestDict
from ..models.datasources_s3_statistics_request import (
    DatasourcesS3StatisticsRequest,
    DatasourcesS3StatisticsRequestDict,
)
from ..models.datasources_search_resources_request import (
    DatasourcesSearchResourcesRequest,
    DatasourcesSearchResourcesRequestDict,
)
from ..models.describe_buckets_response import DescribeBucketsResponse
from ..models.get_bucket_statistics_response import GetBucketStatisticsResponse
from ..models.search_resources_response import SearchResourcesResponse
from ..server.server import Server


class DataSources:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataSourcesWithRawResponse(client, server, auth)

    def describe_buckets(
        self,
        *,
        body: DatasourcesS3Request | DatasourcesS3RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeBucketsResponse:
        """Retrieves (queries) statistical data and other information about one or more S3 buckets that Amazon Macie
        monitors and analyzes for an account.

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
        return unwrap(self._with_raw_response.describe_buckets(body=body, request_options=request_options))

    def get_bucket_statistics(
        self,
        *,
        body: DatasourcesS3StatisticsRequest | DatasourcesS3StatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetBucketStatisticsResponse:
        """Retrieves (queries) aggregated statistical data about all the S3 buckets that Amazon Macie monitors and
        analyzes for an account.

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
        return unwrap(self._with_raw_response.get_bucket_statistics(body=body, request_options=request_options))

    def search_resources(
        self,
        *,
        body: DatasourcesSearchResourcesRequest | DatasourcesSearchResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchResourcesResponse:
        """Retrieves (queries) statistical data and other information about Amazon Web Services resources that Amazon
        Macie monitors and analyzes for an account.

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
        return unwrap(self._with_raw_response.search_resources(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DataSourcesWithRawResponse:
        return self._with_raw_response


class AsyncDataSources:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataSourcesWithRawResponse(client, server, auth)

    async def describe_buckets(
        self,
        *,
        body: DatasourcesS3Request | DatasourcesS3RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeBucketsResponse:
        """Retrieves (queries) statistical data and other information about one or more S3 buckets that Amazon Macie
        monitors and analyzes for an account.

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
        return unwrap(await self._with_raw_response.describe_buckets(body=body, request_options=request_options))

    async def get_bucket_statistics(
        self,
        *,
        body: DatasourcesS3StatisticsRequest | DatasourcesS3StatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetBucketStatisticsResponse:
        """Retrieves (queries) aggregated statistical data about all the S3 buckets that Amazon Macie monitors and
        analyzes for an account.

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
        return unwrap(await self._with_raw_response.get_bucket_statistics(body=body, request_options=request_options))

    async def search_resources(
        self,
        *,
        body: DatasourcesSearchResourcesRequest | DatasourcesSearchResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchResourcesResponse:
        """Retrieves (queries) statistical data and other information about Amazon Web Services resources that Amazon
        Macie monitors and analyzes for an account.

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
        return unwrap(await self._with_raw_response.search_resources(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDataSourcesWithRawResponse:
        return self._with_raw_response


class DataSourcesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_buckets(
        self,
        *,
        body: DatasourcesS3Request | DatasourcesS3RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeBucketsResponse, DescribeBucketsErrorBody]:
        """Retrieves (queries) statistical data and other information about one or more S3 buckets that Amazon Macie
        monitors and analyzes for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datasources/s3"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasourcesS3Request | DatasourcesS3RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeBucketsResponse],
            error_mapper=describe_buckets_error_mapper,
            request_options=request_options,
        )

    def get_bucket_statistics(
        self,
        *,
        body: DatasourcesS3StatisticsRequest | DatasourcesS3StatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBucketStatisticsResponse, GetBucketStatisticsErrorBody]:
        """Retrieves (queries) aggregated statistical data about all the S3 buckets that Amazon Macie monitors and
        analyzes for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datasources/s3/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasourcesS3StatisticsRequest | DatasourcesS3StatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBucketStatisticsResponse],
            error_mapper=get_bucket_statistics_error_mapper,
            request_options=request_options,
        )

    def search_resources(
        self,
        *,
        body: DatasourcesSearchResourcesRequest | DatasourcesSearchResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchResourcesResponse, SearchResourcesErrorBody]:
        """Retrieves (queries) statistical data and other information about Amazon Web Services resources that Amazon
        Macie monitors and analyzes for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datasources/search-resources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasourcesSearchResourcesRequest | DatasourcesSearchResourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchResourcesResponse],
            error_mapper=search_resources_error_mapper,
            request_options=request_options,
        )


class AsyncDataSourcesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_buckets(
        self,
        *,
        body: DatasourcesS3Request | DatasourcesS3RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeBucketsResponse, DescribeBucketsErrorBody]:
        """Retrieves (queries) statistical data and other information about one or more S3 buckets that Amazon Macie
        monitors and analyzes for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datasources/s3"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasourcesS3Request | DatasourcesS3RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeBucketsResponse],
            error_mapper=describe_buckets_error_mapper,
            request_options=request_options,
        )

    async def get_bucket_statistics(
        self,
        *,
        body: DatasourcesS3StatisticsRequest | DatasourcesS3StatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBucketStatisticsResponse, GetBucketStatisticsErrorBody]:
        """Retrieves (queries) aggregated statistical data about all the S3 buckets that Amazon Macie monitors and
        analyzes for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datasources/s3/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasourcesS3StatisticsRequest | DatasourcesS3StatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBucketStatisticsResponse],
            error_mapper=get_bucket_statistics_error_mapper,
            request_options=request_options,
        )

    async def search_resources(
        self,
        *,
        body: DatasourcesSearchResourcesRequest | DatasourcesSearchResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchResourcesResponse, SearchResourcesErrorBody]:
        """Retrieves (queries) statistical data and other information about Amazon Web Services resources that Amazon
        Macie monitors and analyzes for an account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datasources/search-resources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasourcesSearchResourcesRequest | DatasourcesSearchResourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchResourcesResponse],
            error_mapper=search_resources_error_mapper,
            request_options=request_options,
        )
