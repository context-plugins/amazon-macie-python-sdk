<!-- Generated file — do not edit; regenerated with the SDK. -->

# Templates — operations

Accessor: `client.templates` · Source: `amazon_macie/apis/templates.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.templates.get_sensitivity_inspection_template

- **Route**: `GET /templates/sensitivity-inspections/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_sensitivity_inspection_template(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetSensitivityInspectionTemplateResponse`
- **Returns (raw)**: `ApiResult[GetSensitivityInspectionTemplateResponse, GetSensitivityInspectionTemplateErrorBody]`
- **Error**: `GetSensitivityInspectionTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSensitivityInspectionTemplateResponse` | `amazon_macie/models/get_sensitivity_inspection_template_response.py` |
| `GetSensitivityInspectionTemplateErrorBody` | `amazon_macie/errors/get_sensitivity_inspection_template_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.templates.list_sensitivity_inspection_templates

- **Route**: `GET /templates/sensitivity-inspections`
- **Auth**: `sigv4`
- **Signature**: `def list_sensitivity_inspection_templates(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSensitivityInspectionTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListSensitivityInspectionTemplatesResponse, ListSensitivityInspectionTemplatesErrorBody]`
- **Error**: `ListSensitivityInspectionTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSensitivityInspectionTemplatesResponse` | `amazon_macie/models/list_sensitivity_inspection_templates_response.py` |
| `ListSensitivityInspectionTemplatesErrorBody` | `amazon_macie/errors/list_sensitivity_inspection_templates_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.templates.update_sensitivity_inspection_template

- **Route**: `PUT /templates/sensitivity-inspections/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_sensitivity_inspection_template(id_: str, *, body: TemplatesSensitivityInspectionsRequest | TemplatesSensitivityInspectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateSensitivityInspectionTemplateErrorBody]`
- **Error**: `UpdateSensitivityInspectionTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TemplatesSensitivityInspectionsRequest` | `amazon_macie/models/templates_sensitivity_inspections_request.py` |
| `TemplatesSensitivityInspectionsRequestDict` | `amazon_macie/models/templates_sensitivity_inspections_request.py` |
| `UpdateSensitivityInspectionTemplateErrorBody` | `amazon_macie/errors/update_sensitivity_inspection_template_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

