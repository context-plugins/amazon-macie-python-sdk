<!-- Generated file — do not edit; regenerated with the SDK. -->

# Findingsfilters — operations

Accessor: `client.findingsfilters` · Source: `amazon_macie/apis/findingsfilters.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.findingsfilters.create_findings_filter

- **Route**: `POST /findingsfilters`
- **Auth**: `sigv4`
- **Signature**: `def create_findings_filter(*, body: FindingsfiltersRequest | FindingsfiltersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateFindingsFilterResponse`
- **Returns (raw)**: `ApiResult[CreateFindingsFilterResponse, CreateFindingsFilterErrorBody]`
- **Error**: `CreateFindingsFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsfiltersRequest` | `amazon_macie/models/findingsfilters_request.py` |
| `FindingsfiltersRequestDict` | `amazon_macie/models/findingsfilters_request.py` |
| `CreateFindingsFilterResponse` | `amazon_macie/models/create_findings_filter_response.py` |
| `CreateFindingsFilterErrorBody` | `amazon_macie/errors/create_findings_filter_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findingsfilters.delete_findings_filter

- **Route**: `DELETE /findingsfilters/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_findings_filter(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFindingsFilterErrorBody]`
- **Error**: `DeleteFindingsFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFindingsFilterErrorBody` | `amazon_macie/errors/delete_findings_filter_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findingsfilters.get_findings_filter

- **Route**: `GET /findingsfilters/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_findings_filter(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetFindingsFilterResponse`
- **Returns (raw)**: `ApiResult[GetFindingsFilterResponse, GetFindingsFilterErrorBody]`
- **Error**: `GetFindingsFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFindingsFilterResponse` | `amazon_macie/models/get_findings_filter_response.py` |
| `GetFindingsFilterErrorBody` | `amazon_macie/errors/get_findings_filter_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findingsfilters.list_findings_filters

- **Route**: `GET /findingsfilters`
- **Auth**: `sigv4`
- **Signature**: `def list_findings_filters(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListFindingsFiltersResponse`
- **Returns (raw)**: `ApiResult[ListFindingsFiltersResponse, ListFindingsFiltersErrorBody]`
- **Error**: `ListFindingsFiltersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFindingsFiltersResponse` | `amazon_macie/models/list_findings_filters_response.py` |
| `ListFindingsFiltersErrorBody` | `amazon_macie/errors/list_findings_filters_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findingsfilters.update_findings_filter

- **Route**: `PATCH /findingsfilters/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_findings_filter(id_: str, *, body: FindingsfiltersRequestUpdateFindingsFilter | FindingsfiltersRequestUpdateFindingsFilterDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UpdateFindingsFilterResponse`
- **Returns (raw)**: `ApiResult[UpdateFindingsFilterResponse, UpdateFindingsFilterErrorBody]`
- **Error**: `UpdateFindingsFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsfiltersRequestUpdateFindingsFilter` | `amazon_macie/models/findingsfilters_request_update_findings_filter.py` |
| `FindingsfiltersRequestUpdateFindingsFilterDict` | `amazon_macie/models/findingsfilters_request_update_findings_filter.py` |
| `UpdateFindingsFilterResponse` | `amazon_macie/models/update_findings_filter_response.py` |
| `UpdateFindingsFilterErrorBody` | `amazon_macie/errors/update_findings_filter_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

