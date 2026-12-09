<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClassificationExportConfigurationApi — operations

Accessor: `client.classification_export_configuration_api` · Source: `amazon_macie/apis/classification_export_configuration_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.classification_export_configuration_api.get_classification_export_configuration

- **Route**: `GET /classification-export-configuration`
- **Auth**: `sigv4`
- **Signature**: `def get_classification_export_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetClassificationExportConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetClassificationExportConfigurationResponse, GetClassificationExportConfigurationErrorBody]`
- **Error**: `GetClassificationExportConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetClassificationExportConfigurationResponse` | `amazon_macie/models/get_classification_export_configuration_response.py` |
| `GetClassificationExportConfigurationErrorBody` | `amazon_macie/errors/get_classification_export_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.classification_export_configuration_api.put_classification_export_configuration

- **Route**: `PUT /classification-export-configuration`
- **Auth**: `sigv4`
- **Signature**: `def put_classification_export_configuration(*, body: ClassificationExportConfigurationRequest | ClassificationExportConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutClassificationExportConfigurationResponse`
- **Returns (raw)**: `ApiResult[PutClassificationExportConfigurationResponse, PutClassificationExportConfigurationErrorBody]`
- **Error**: `PutClassificationExportConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClassificationExportConfigurationRequest` | `amazon_macie/models/classification_export_configuration_request.py` |
| `ClassificationExportConfigurationRequestDict` | `amazon_macie/models/classification_export_configuration_request.py` |
| `PutClassificationExportConfigurationResponse` | `amazon_macie/models/put_classification_export_configuration_response.py` |
| `PutClassificationExportConfigurationErrorBody` | `amazon_macie/errors/put_classification_export_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

