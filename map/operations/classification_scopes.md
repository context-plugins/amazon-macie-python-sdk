<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClassificationScopes — operations

Accessor: `client.classification_scopes` · Source: `amazon_macie/apis/classification_scopes.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.classification_scopes.get_classification_scope

- **Route**: `GET /classification-scopes/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_classification_scope(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetClassificationScopeResponse`
- **Returns (raw)**: `ApiResult[GetClassificationScopeResponse, GetClassificationScopeErrorBody]`
- **Error**: `GetClassificationScopeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetClassificationScopeResponse` | `amazon_macie/models/get_classification_scope_response.py` |
| `GetClassificationScopeErrorBody` | `amazon_macie/errors/get_classification_scope_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.classification_scopes.list_classification_scopes

- **Route**: `GET /classification-scopes`
- **Auth**: `sigv4`
- **Signature**: `def list_classification_scopes(*, name: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `name` — query · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListClassificationScopesResponse`
- **Returns (raw)**: `ApiResult[ListClassificationScopesResponse, ListClassificationScopesErrorBody]`
- **Error**: `ListClassificationScopesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListClassificationScopesResponse` | `amazon_macie/models/list_classification_scopes_response.py` |
| `ListClassificationScopesErrorBody` | `amazon_macie/errors/list_classification_scopes_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.classification_scopes.update_classification_scope

- **Route**: `PATCH /classification-scopes/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_classification_scope(id_: str, *, body: ClassificationScopesRequest | ClassificationScopesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateClassificationScopeErrorBody]`
- **Error**: `UpdateClassificationScopeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClassificationScopesRequest` | `amazon_macie/models/classification_scopes_request.py` |
| `ClassificationScopesRequestDict` | `amazon_macie/models/classification_scopes_request.py` |
| `UpdateClassificationScopeErrorBody` | `amazon_macie/errors/update_classification_scope_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

