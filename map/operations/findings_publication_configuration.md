<!-- Generated file — do not edit; regenerated with the SDK. -->

# FindingsPublicationConfiguration — operations

Accessor: `client.findings_publication_configuration` · Source: `amazon_macie/apis/findings_publication_configuration.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.findings_publication_configuration.get_findings_publication_configuration

- **Route**: `GET /findings-publication-configuration`
- **Auth**: `sigv4`
- **Signature**: `def get_findings_publication_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetFindingsPublicationConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetFindingsPublicationConfigurationResponse, GetFindingsPublicationConfigurationErrorBody]`
- **Error**: `GetFindingsPublicationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFindingsPublicationConfigurationResponse` | `amazon_macie/models/get_findings_publication_configuration_response.py` |
| `GetFindingsPublicationConfigurationErrorBody` | `amazon_macie/errors/get_findings_publication_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.findings_publication_configuration.put_findings_publication_configuration

- **Route**: `PUT /findings-publication-configuration`
- **Auth**: `sigv4`
- **Signature**: `def put_findings_publication_configuration(*, body: FindingsPublicationConfigurationRequest | FindingsPublicationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutFindingsPublicationConfigurationErrorBody]`
- **Error**: `PutFindingsPublicationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsPublicationConfigurationRequest` | `amazon_macie/models/findings_publication_configuration_request.py` |
| `FindingsPublicationConfigurationRequestDict` | `amazon_macie/models/findings_publication_configuration_request.py` |
| `PutFindingsPublicationConfigurationErrorBody` | `amazon_macie/errors/put_findings_publication_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

