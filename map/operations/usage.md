<!-- Generated file — do not edit; regenerated with the SDK. -->

# Usage — operations

Accessor: `client.usage` · Source: `amazon_macie/apis/usage.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.usage.get_usage_statistics

- **Route**: `POST /usage/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_usage_statistics(*, body: UsageStatisticsRequest | UsageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetUsageStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetUsageStatisticsResponse, GetUsageStatisticsErrorBody]`
- **Error**: `GetUsageStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageStatisticsRequest` | `amazon_macie/models/usage_statistics_request.py` |
| `UsageStatisticsRequestDict` | `amazon_macie/models/usage_statistics_request.py` |
| `GetUsageStatisticsResponse` | `amazon_macie/models/get_usage_statistics_response.py` |
| `GetUsageStatisticsErrorBody` | `amazon_macie/errors/get_usage_statistics_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.usage.get_usage_totals

- **Route**: `GET /usage`
- **Auth**: `sigv4`
- **Signature**: `def get_usage_totals(*, time_range: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `time_range` — query `timeRange`
- **Returns (parsed)**: `GetUsageTotalsResponse`
- **Returns (raw)**: `ApiResult[GetUsageTotalsResponse, GetUsageTotalsErrorBody]`
- **Error**: `GetUsageTotalsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetUsageTotalsResponse` | `amazon_macie/models/get_usage_totals_response.py` |
| `GetUsageTotalsErrorBody` | `amazon_macie/errors/get_usage_totals_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

