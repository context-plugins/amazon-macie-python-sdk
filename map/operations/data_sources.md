<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataSources — operations

Accessor: `client.data_sources` · Source: `amazon_macie/apis/data_sources.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_sources.describe_buckets

- **Route**: `POST /datasources/s3`
- **Auth**: `sigv4`
- **Signature**: `def describe_buckets(*, body: DatasourcesS3Request | DatasourcesS3RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeBucketsResponse`
- **Returns (raw)**: `ApiResult[DescribeBucketsResponse, DescribeBucketsErrorBody]`
- **Error**: `DescribeBucketsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasourcesS3Request` | `amazon_macie/models/datasources_s3_request.py` |
| `DatasourcesS3RequestDict` | `amazon_macie/models/datasources_s3_request.py` |
| `DescribeBucketsResponse` | `amazon_macie/models/describe_buckets_response.py` |
| `DescribeBucketsErrorBody` | `amazon_macie/errors/describe_buckets_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.data_sources.get_bucket_statistics

- **Route**: `POST /datasources/s3/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_bucket_statistics(*, body: DatasourcesS3StatisticsRequest | DatasourcesS3StatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetBucketStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetBucketStatisticsResponse, GetBucketStatisticsErrorBody]`
- **Error**: `GetBucketStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasourcesS3StatisticsRequest` | `amazon_macie/models/datasources_s3_statistics_request.py` |
| `DatasourcesS3StatisticsRequestDict` | `amazon_macie/models/datasources_s3_statistics_request.py` |
| `GetBucketStatisticsResponse` | `amazon_macie/models/get_bucket_statistics_response.py` |
| `GetBucketStatisticsErrorBody` | `amazon_macie/errors/get_bucket_statistics_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.data_sources.search_resources

- **Route**: `POST /datasources/search-resources`
- **Auth**: `sigv4`
- **Signature**: `def search_resources(*, body: DatasourcesSearchResourcesRequest | DatasourcesSearchResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchResourcesResponse`
- **Returns (raw)**: `ApiResult[SearchResourcesResponse, SearchResourcesErrorBody]`
- **Error**: `SearchResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasourcesSearchResourcesRequest` | `amazon_macie/models/datasources_search_resources_request.py` |
| `DatasourcesSearchResourcesRequestDict` | `amazon_macie/models/datasources_search_resources_request.py` |
| `SearchResourcesResponse` | `amazon_macie/models/search_resources_response.py` |
| `SearchResourcesErrorBody` | `amazon_macie/errors/search_resources_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

