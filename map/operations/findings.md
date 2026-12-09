<!-- Generated file — do not edit; regenerated with the SDK. -->

# Findings — operations

Accessor: `client.findings` · Source: `amazon_macie/apis/findings.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.findings.create_sample_findings

- **Route**: `POST /findings/sample`
- **Auth**: `sigv4`
- **Signature**: `def create_sample_findings(*, body: FindingsSampleRequest | FindingsSampleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateSampleFindingsErrorBody]`
- **Error**: `CreateSampleFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsSampleRequest` | `amazon_macie/models/findings_sample_request.py` |
| `FindingsSampleRequestDict` | `amazon_macie/models/findings_sample_request.py` |
| `CreateSampleFindingsErrorBody` | `amazon_macie/errors/create_sample_findings_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findings.get_finding_statistics

- **Route**: `POST /findings/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_finding_statistics(*, body: FindingsStatisticsRequest | FindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetFindingStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetFindingStatisticsResponse, GetFindingStatisticsErrorBody]`
- **Error**: `GetFindingStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsStatisticsRequest` | `amazon_macie/models/findings_statistics_request.py` |
| `FindingsStatisticsRequestDict` | `amazon_macie/models/findings_statistics_request.py` |
| `GetFindingStatisticsResponse` | `amazon_macie/models/get_finding_statistics_response.py` |
| `GetFindingStatisticsErrorBody` | `amazon_macie/errors/get_finding_statistics_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findings.get_findings

- **Route**: `POST /findings/describe`
- **Auth**: `sigv4`
- **Signature**: `def get_findings(*, body: FindingsDescribeRequest | FindingsDescribeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetFindingsResponse`
- **Returns (raw)**: `ApiResult[GetFindingsResponse, GetFindingsErrorBody]`
- **Error**: `GetFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsDescribeRequest` | `amazon_macie/models/findings_describe_request.py` |
| `FindingsDescribeRequestDict` | `amazon_macie/models/findings_describe_request.py` |
| `GetFindingsResponse` | `amazon_macie/models/get_findings_response.py` |
| `GetFindingsErrorBody` | `amazon_macie/errors/get_findings_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findings.get_sensitive_data_occurrences

- **Route**: `GET /findings/{findingId}/reveal`
- **Auth**: `sigv4`
- **Signature**: `def get_sensitive_data_occurrences(finding_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `finding_id`
- **Params**: `finding_id` — path `findingId`
- **Returns (parsed)**: `GetSensitiveDataOccurrencesResponse`
- **Returns (raw)**: `ApiResult[GetSensitiveDataOccurrencesResponse, GetSensitiveDataOccurrencesErrorBody]`
- **Error**: `GetSensitiveDataOccurrencesErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `UnprocessableEntityException` [422] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSensitiveDataOccurrencesResponse` | `amazon_macie/models/get_sensitive_data_occurrences_response.py` |
| `GetSensitiveDataOccurrencesErrorBody` | `amazon_macie/errors/get_sensitive_data_occurrences_error.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `UnprocessableEntityException` | `amazon_macie/models/unprocessable_entity_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findings.get_sensitive_data_occurrences_availability

- **Route**: `GET /findings/{findingId}/reveal/availability`
- **Auth**: `sigv4`
- **Signature**: `def get_sensitive_data_occurrences_availability(finding_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `finding_id`
- **Params**: `finding_id` — path `findingId`
- **Returns (parsed)**: `GetSensitiveDataOccurrencesAvailabilityResponse`
- **Returns (raw)**: `ApiResult[GetSensitiveDataOccurrencesAvailabilityResponse, GetSensitiveDataOccurrencesAvailabilityErrorBody]`
- **Error**: `GetSensitiveDataOccurrencesAvailabilityErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSensitiveDataOccurrencesAvailabilityResponse` | `amazon_macie/models/get_sensitive_data_occurrences_availability_response.py` |
| `GetSensitiveDataOccurrencesAvailabilityErrorBody` | `amazon_macie/errors/get_sensitive_data_occurrences_availability_error.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findings.list_findings

- **Route**: `POST /findings`
- **Auth**: `sigv4`
- **Signature**: `def list_findings(*, body: FindingsRequest | FindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListFindingsResponse`
- **Returns (raw)**: `ApiResult[ListFindingsResponse, ListFindingsErrorBody]`
- **Error**: `ListFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsRequest` | `amazon_macie/models/findings_request.py` |
| `FindingsRequestDict` | `amazon_macie/models/findings_request.py` |
| `ListFindingsResponse` | `amazon_macie/models/list_findings_response.py` |
| `ListFindingsErrorBody` | `amazon_macie/errors/list_findings_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

