<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomDataIdentifiersApi — operations

Accessor: `client.custom_data_identifiers_api` · Source: `amazon_macie/apis/custom_data_identifiers_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_data_identifiers_api.batch_get_custom_data_identifiers

- **Route**: `POST /custom-data-identifiers/get`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_custom_data_identifiers(*, body: CustomDataIdentifiersGetRequest | CustomDataIdentifiersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetCustomDataIdentifiersResponse`
- **Returns (raw)**: `ApiResult[BatchGetCustomDataIdentifiersResponse, BatchGetCustomDataIdentifiersErrorBody]`
- **Error**: `BatchGetCustomDataIdentifiersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDataIdentifiersGetRequest` | `amazon_macie/models/custom_data_identifiers_get_request.py` |
| `CustomDataIdentifiersGetRequestDict` | `amazon_macie/models/custom_data_identifiers_get_request.py` |
| `BatchGetCustomDataIdentifiersResponse` | `amazon_macie/models/batch_get_custom_data_identifiers_response.py` |
| `BatchGetCustomDataIdentifiersErrorBody` | `amazon_macie/errors/batch_get_custom_data_identifiers_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.custom_data_identifiers_api.create_custom_data_identifier

- **Route**: `POST /custom-data-identifiers`
- **Auth**: `sigv4`
- **Signature**: `def create_custom_data_identifier(*, body: CustomDataIdentifiersRequest | CustomDataIdentifiersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCustomDataIdentifierResponse`
- **Returns (raw)**: `ApiResult[CreateCustomDataIdentifierResponse, CreateCustomDataIdentifierErrorBody]`
- **Error**: `CreateCustomDataIdentifierErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDataIdentifiersRequest` | `amazon_macie/models/custom_data_identifiers_request.py` |
| `CustomDataIdentifiersRequestDict` | `amazon_macie/models/custom_data_identifiers_request.py` |
| `CreateCustomDataIdentifierResponse` | `amazon_macie/models/create_custom_data_identifier_response.py` |
| `CreateCustomDataIdentifierErrorBody` | `amazon_macie/errors/create_custom_data_identifier_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.custom_data_identifiers_api.delete_custom_data_identifier

- **Route**: `DELETE /custom-data-identifiers/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_custom_data_identifier(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCustomDataIdentifierErrorBody]`
- **Error**: `DeleteCustomDataIdentifierErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCustomDataIdentifierErrorBody` | `amazon_macie/errors/delete_custom_data_identifier_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.custom_data_identifiers_api.get_custom_data_identifier

- **Route**: `GET /custom-data-identifiers/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_custom_data_identifier(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetCustomDataIdentifierResponse`
- **Returns (raw)**: `ApiResult[GetCustomDataIdentifierResponse, GetCustomDataIdentifierErrorBody]`
- **Error**: `GetCustomDataIdentifierErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCustomDataIdentifierResponse` | `amazon_macie/models/get_custom_data_identifier_response.py` |
| `GetCustomDataIdentifierErrorBody` | `amazon_macie/errors/get_custom_data_identifier_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.custom_data_identifiers_api.list_custom_data_identifiers

- **Route**: `POST /custom-data-identifiers/list`
- **Auth**: `sigv4`
- **Signature**: `def list_custom_data_identifiers(*, body: CustomDataIdentifiersListRequest | CustomDataIdentifiersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCustomDataIdentifiersResponse`
- **Returns (raw)**: `ApiResult[ListCustomDataIdentifiersResponse, ListCustomDataIdentifiersErrorBody]`
- **Error**: `ListCustomDataIdentifiersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDataIdentifiersListRequest` | `amazon_macie/models/custom_data_identifiers_list_request.py` |
| `CustomDataIdentifiersListRequestDict` | `amazon_macie/models/custom_data_identifiers_list_request.py` |
| `ListCustomDataIdentifiersResponse` | `amazon_macie/models/list_custom_data_identifiers_response.py` |
| `ListCustomDataIdentifiersErrorBody` | `amazon_macie/errors/list_custom_data_identifiers_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.custom_data_identifiers_api.test_custom_data_identifier

- **Route**: `POST /custom-data-identifiers/test`
- **Auth**: `sigv4`
- **Signature**: `def test_custom_data_identifier(*, body: CustomDataIdentifiersTestRequest | CustomDataIdentifiersTestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TestCustomDataIdentifierResponse`
- **Returns (raw)**: `ApiResult[TestCustomDataIdentifierResponse, TestCustomDataIdentifierErrorBody]`
- **Error**: `TestCustomDataIdentifierErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDataIdentifiersTestRequest` | `amazon_macie/models/custom_data_identifiers_test_request.py` |
| `CustomDataIdentifiersTestRequestDict` | `amazon_macie/models/custom_data_identifiers_test_request.py` |
| `TestCustomDataIdentifierResponse` | `amazon_macie/models/test_custom_data_identifier_response.py` |
| `TestCustomDataIdentifierErrorBody` | `amazon_macie/errors/test_custom_data_identifier_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

