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
from ..errors.get_resource_profile_error import GetResourceProfileErrorBody, get_resource_profile_error_mapper
from ..errors.list_resource_profile_artifacts_error import (
    ListResourceProfileArtifactsErrorBody,
    list_resource_profile_artifacts_error_mapper,
)
from ..errors.list_resource_profile_detections_error import (
    ListResourceProfileDetectionsErrorBody,
    list_resource_profile_detections_error_mapper,
)
from ..errors.update_resource_profile_detections_error import (
    UpdateResourceProfileDetectionsErrorBody,
    update_resource_profile_detections_error_mapper,
)
from ..errors.update_resource_profile_error import UpdateResourceProfileErrorBody, update_resource_profile_error_mapper
from ..models.get_resource_profile_response import GetResourceProfileResponse
from ..models.list_resource_profile_artifacts_response import ListResourceProfileArtifactsResponse
from ..models.list_resource_profile_detections_response import ListResourceProfileDetectionsResponse
from ..models.resource_profiles_detections_request import (
    ResourceProfilesDetectionsRequest,
    ResourceProfilesDetectionsRequestDict,
)
from ..models.resource_profiles_request import ResourceProfilesRequest, ResourceProfilesRequestDict
from ..server.server import Server


class ResourceProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourceProfilesWithRawResponse(client, server, auth)

    def get_resource_profile(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetResourceProfileResponse:
        """Retrieves (queries) sensitive data discovery statistics and the sensitivity score for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_resource_profile(resource_arn, request_options=request_options))

    def list_resource_profile_artifacts(
        self, resource_arn: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ListResourceProfileArtifactsResponse:
        """Retrieves information about objects that Amazon Macie selected from an S3 bucket for automated sensitive data
        discovery.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_resource_profile_artifacts(
                resource_arn, next_token=next_token, request_options=request_options
            ),
        )

    def list_resource_profile_detections(
        self,
        resource_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListResourceProfileDetectionsResponse:
        """Retrieves information about the types and amount of sensitive data that Amazon Macie found in an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_resource_profile_detections(
                resource_arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_resource_profile(
        self,
        resource_arn: str,
        *,
        body: ResourceProfilesRequest | ResourceProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the sensitivity score for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_resource_profile(resource_arn, body=body, request_options=request_options)
        )

    def update_resource_profile_detections(
        self,
        resource_arn: str,
        *,
        body: ResourceProfilesDetectionsRequest | ResourceProfilesDetectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the sensitivity scoring settings for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_resource_profile_detections(
                resource_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ResourceProfilesWithRawResponse:
        return self._with_raw_response


class AsyncResourceProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourceProfilesWithRawResponse(client, server, auth)

    async def get_resource_profile(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetResourceProfileResponse:
        """Retrieves (queries) sensitive data discovery statistics and the sensitivity score for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_resource_profile(resource_arn, request_options=request_options))

    async def list_resource_profile_artifacts(
        self,
        resource_arn: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListResourceProfileArtifactsResponse:
        """Retrieves information about objects that Amazon Macie selected from an S3 bucket for automated sensitive data
        discovery.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_resource_profile_artifacts(
                resource_arn, next_token=next_token, request_options=request_options
            ),
        )

    async def list_resource_profile_detections(
        self,
        resource_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListResourceProfileDetectionsResponse:
        """Retrieves information about the types and amount of sensitive data that Amazon Macie found in an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_resource_profile_detections(
                resource_arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_resource_profile(
        self,
        resource_arn: str,
        *,
        body: ResourceProfilesRequest | ResourceProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the sensitivity score for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_resource_profile(
                resource_arn, body=body, request_options=request_options
            ),
        )

    async def update_resource_profile_detections(
        self,
        resource_arn: str,
        *,
        body: ResourceProfilesDetectionsRequest | ResourceProfilesDetectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the sensitivity scoring settings for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_resource_profile_detections(
                resource_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncResourceProfilesWithRawResponse:
        return self._with_raw_response


class ResourceProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_resource_profile(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourceProfileResponse, GetResourceProfileErrorBody]:
        """Retrieves (queries) sensitive data discovery statistics and the sensitivity score for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resource-profiles"),
            query_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourceProfileResponse],
            error_mapper=get_resource_profile_error_mapper,
            request_options=request_options,
        )

    def list_resource_profile_artifacts(
        self, resource_arn: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListResourceProfileArtifactsResponse, ListResourceProfileArtifactsErrorBody]:
        """Retrieves information about objects that Amazon Macie selected from an S3 bucket for automated sensitive data
        discovery.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resource-profiles/artifacts"),
            query_params=[param[str]("resourceArn", resource_arn), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListResourceProfileArtifactsResponse],
            error_mapper=list_resource_profile_artifacts_error_mapper,
            request_options=request_options,
        )

    def list_resource_profile_detections(
        self,
        resource_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResourceProfileDetectionsResponse, ListResourceProfileDetectionsErrorBody]:
        """Retrieves information about the types and amount of sensitive data that Amazon Macie found in an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resource-profiles/detections"),
            query_params=[
                param[str]("resourceArn", resource_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListResourceProfileDetectionsResponse],
            error_mapper=list_resource_profile_detections_error_mapper,
            request_options=request_options,
        )

    def update_resource_profile(
        self,
        resource_arn: str,
        *,
        body: ResourceProfilesRequest | ResourceProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourceProfileErrorBody]:
        """Updates the sensitivity score for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/resource-profiles"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceProfilesRequest | ResourceProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_resource_profile_error_mapper,
            request_options=request_options,
        )

    def update_resource_profile_detections(
        self,
        resource_arn: str,
        *,
        body: ResourceProfilesDetectionsRequest | ResourceProfilesDetectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourceProfileDetectionsErrorBody]:
        """Updates the sensitivity scoring settings for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/resource-profiles/detections"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceProfilesDetectionsRequest | ResourceProfilesDetectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_resource_profile_detections_error_mapper,
            request_options=request_options,
        )


class AsyncResourceProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_resource_profile(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourceProfileResponse, GetResourceProfileErrorBody]:
        """Retrieves (queries) sensitive data discovery statistics and the sensitivity score for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resource-profiles"),
            query_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourceProfileResponse],
            error_mapper=get_resource_profile_error_mapper,
            request_options=request_options,
        )

    async def list_resource_profile_artifacts(
        self,
        resource_arn: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResourceProfileArtifactsResponse, ListResourceProfileArtifactsErrorBody]:
        """Retrieves information about objects that Amazon Macie selected from an S3 bucket for automated sensitive data
        discovery.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resource-profiles/artifacts"),
            query_params=[param[str]("resourceArn", resource_arn), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListResourceProfileArtifactsResponse],
            error_mapper=list_resource_profile_artifacts_error_mapper,
            request_options=request_options,
        )

    async def list_resource_profile_detections(
        self,
        resource_arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResourceProfileDetectionsResponse, ListResourceProfileDetectionsErrorBody]:
        """Retrieves information about the types and amount of sensitive data that Amazon Macie found in an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            max_results: The maximum number of items to include in each page of a paginated response.
            next_token: The nextToken string that specifies which page of results to return in a paginated response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/resource-profiles/detections"),
            query_params=[
                param[str]("resourceArn", resource_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListResourceProfileDetectionsResponse],
            error_mapper=list_resource_profile_detections_error_mapper,
            request_options=request_options,
        )

    async def update_resource_profile(
        self,
        resource_arn: str,
        *,
        body: ResourceProfilesRequest | ResourceProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourceProfileErrorBody]:
        """Updates the sensitivity score for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/resource-profiles"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceProfilesRequest | ResourceProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_resource_profile_error_mapper,
            request_options=request_options,
        )

    async def update_resource_profile_detections(
        self,
        resource_arn: str,
        *,
        body: ResourceProfilesDetectionsRequest | ResourceProfilesDetectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourceProfileDetectionsErrorBody]:
        """Updates the sensitivity scoring settings for an S3 bucket.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the S3 bucket that the request applies to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/resource-profiles/detections"),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceProfilesDetectionsRequest | ResourceProfilesDetectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_resource_profile_detections_error_mapper,
            request_options=request_options,
        )
