<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `amazon_macie/apis/jobs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.create_classification_job

- **Route**: `POST /jobs`
- **Auth**: `sigv4`
- **Signature**: `def create_classification_job(*, body: JobsRequest | JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateClassificationJobResponse`
- **Returns (raw)**: `ApiResult[CreateClassificationJobResponse, CreateClassificationJobErrorBody]`
- **Error**: `CreateClassificationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsRequest` | `amazon_macie/models/jobs_request.py` |
| `JobsRequestDict` | `amazon_macie/models/jobs_request.py` |
| `CreateClassificationJobResponse` | `amazon_macie/models/create_classification_job_response.py` |
| `CreateClassificationJobErrorBody` | `amazon_macie/errors/create_classification_job_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.jobs.describe_classification_job

- **Route**: `GET /jobs/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def describe_classification_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId`
- **Returns (parsed)**: `DescribeClassificationJobResponse`
- **Returns (raw)**: `ApiResult[DescribeClassificationJobResponse, DescribeClassificationJobErrorBody]`
- **Error**: `DescribeClassificationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeClassificationJobResponse` | `amazon_macie/models/describe_classification_job_response.py` |
| `DescribeClassificationJobErrorBody` | `amazon_macie/errors/describe_classification_job_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.jobs.list_classification_jobs

- **Route**: `POST /jobs/list`
- **Auth**: `sigv4`
- **Signature**: `def list_classification_jobs(*, body: JobsListRequest | JobsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListClassificationJobsResponse`
- **Returns (raw)**: `ApiResult[ListClassificationJobsResponse, ListClassificationJobsErrorBody]`
- **Error**: `ListClassificationJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsListRequest` | `amazon_macie/models/jobs_list_request.py` |
| `JobsListRequestDict` | `amazon_macie/models/jobs_list_request.py` |
| `ListClassificationJobsResponse` | `amazon_macie/models/list_classification_jobs_response.py` |
| `ListClassificationJobsErrorBody` | `amazon_macie/errors/list_classification_jobs_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.jobs.update_classification_job

- **Route**: `PATCH /jobs/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def update_classification_job(job_id: str, *, body: JobsRequestUpdateClassificationJob | JobsRequestUpdateClassificationJobDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateClassificationJobErrorBody]`
- **Error**: `UpdateClassificationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsRequestUpdateClassificationJob` | `amazon_macie/models/jobs_request_update_classification_job.py` |
| `JobsRequestUpdateClassificationJobDict` | `amazon_macie/models/jobs_request_update_classification_job.py` |
| `UpdateClassificationJobErrorBody` | `amazon_macie/errors/update_classification_job_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

