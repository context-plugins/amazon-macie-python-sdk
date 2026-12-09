<!-- Generated file — do not edit; regenerated with the SDK. -->

# AllowLists — operations

Accessor: `client.allow_lists` · Source: `amazon_macie/apis/allow_lists.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.allow_lists.create_allow_list

- **Route**: `POST /allow-lists`
- **Auth**: `sigv4`
- **Signature**: `def create_allow_list(*, body: AllowListsRequest | AllowListsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAllowListResponse`
- **Returns (raw)**: `ApiResult[CreateAllowListResponse, CreateAllowListErrorBody]`
- **Error**: `CreateAllowListErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AllowListsRequest` | `amazon_macie/models/allow_lists_request.py` |
| `AllowListsRequestDict` | `amazon_macie/models/allow_lists_request.py` |
| `CreateAllowListResponse` | `amazon_macie/models/create_allow_list_response.py` |
| `CreateAllowListErrorBody` | `amazon_macie/errors/create_allow_list_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.allow_lists.delete_allow_list

- **Route**: `DELETE /allow-lists/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_allow_list(id_: str, *, ignore_job_checks: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `ignore_job_checks` — query `ignoreJobChecks`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAllowListErrorBody]`
- **Error**: `DeleteAllowListErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAllowListErrorBody` | `amazon_macie/errors/delete_allow_list_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.allow_lists.get_allow_list

- **Route**: `GET /allow-lists/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_allow_list(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetAllowListResponse`
- **Returns (raw)**: `ApiResult[GetAllowListResponse, GetAllowListErrorBody]`
- **Error**: `GetAllowListErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAllowListResponse` | `amazon_macie/models/get_allow_list_response.py` |
| `GetAllowListErrorBody` | `amazon_macie/errors/get_allow_list_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.allow_lists.list_allow_lists

- **Route**: `GET /allow-lists`
- **Auth**: `sigv4`
- **Signature**: `def list_allow_lists(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAllowListsResponse`
- **Returns (raw)**: `ApiResult[ListAllowListsResponse, ListAllowListsErrorBody]`
- **Error**: `ListAllowListsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAllowListsResponse` | `amazon_macie/models/list_allow_lists_response.py` |
| `ListAllowListsErrorBody` | `amazon_macie/errors/list_allow_lists_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.allow_lists.update_allow_list

- **Route**: `PUT /allow-lists/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_allow_list(id_: str, *, body: AllowListsRequestUpdateAllowList | AllowListsRequestUpdateAllowListDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UpdateAllowListResponse`
- **Returns (raw)**: `ApiResult[UpdateAllowListResponse, UpdateAllowListErrorBody]`
- **Error**: `UpdateAllowListErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AllowListsRequestUpdateAllowList` | `amazon_macie/models/allow_lists_request_update_allow_list.py` |
| `AllowListsRequestUpdateAllowListDict` | `amazon_macie/models/allow_lists_request_update_allow_list.py` |
| `UpdateAllowListResponse` | `amazon_macie/models/update_allow_list_response.py` |
| `UpdateAllowListErrorBody` | `amazon_macie/errors/update_allow_list_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

