<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourceProfiles — operations

Accessor: `client.resource_profiles` · Source: `amazon_macie/apis/resource_profiles.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource_profiles.get_resource_profile

- **Route**: `GET /resource-profiles`
- **Auth**: `sigv4`
- **Signature**: `def get_resource_profile(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn`
- **Returns (parsed)**: `GetResourceProfileResponse`
- **Returns (raw)**: `ApiResult[GetResourceProfileResponse, GetResourceProfileErrorBody]`
- **Error**: `GetResourceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourceProfileResponse` | `amazon_macie/models/get_resource_profile_response.py` |
| `GetResourceProfileErrorBody` | `amazon_macie/errors/get_resource_profile_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.resource_profiles.list_resource_profile_artifacts

- **Route**: `GET /resource-profiles/artifacts`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_profile_artifacts(resource_arn: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListResourceProfileArtifactsResponse`
- **Returns (raw)**: `ApiResult[ListResourceProfileArtifactsResponse, ListResourceProfileArtifactsErrorBody]`
- **Error**: `ListResourceProfileArtifactsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListResourceProfileArtifactsResponse` | `amazon_macie/models/list_resource_profile_artifacts_response.py` |
| `ListResourceProfileArtifactsErrorBody` | `amazon_macie/errors/list_resource_profile_artifacts_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.resource_profiles.list_resource_profile_detections

- **Route**: `GET /resource-profiles/detections`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_profile_detections(resource_arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListResourceProfileDetectionsResponse`
- **Returns (raw)**: `ApiResult[ListResourceProfileDetectionsResponse, ListResourceProfileDetectionsErrorBody]`
- **Error**: `ListResourceProfileDetectionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListResourceProfileDetectionsResponse` | `amazon_macie/models/list_resource_profile_detections_response.py` |
| `ListResourceProfileDetectionsErrorBody` | `amazon_macie/errors/list_resource_profile_detections_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.resource_profiles.update_resource_profile

- **Route**: `PATCH /resource-profiles`
- **Auth**: `sigv4`
- **Signature**: `def update_resource_profile(resource_arn: str, *, body: ResourceProfilesRequest | ResourceProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateResourceProfileErrorBody]`
- **Error**: `UpdateResourceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceProfilesRequest` | `amazon_macie/models/resource_profiles_request.py` |
| `ResourceProfilesRequestDict` | `amazon_macie/models/resource_profiles_request.py` |
| `UpdateResourceProfileErrorBody` | `amazon_macie/errors/update_resource_profile_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.resource_profiles.update_resource_profile_detections

- **Route**: `PATCH /resource-profiles/detections`
- **Auth**: `sigv4`
- **Signature**: `def update_resource_profile_detections(resource_arn: str, *, body: ResourceProfilesDetectionsRequest | ResourceProfilesDetectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateResourceProfileDetectionsErrorBody]`
- **Error**: `UpdateResourceProfileDetectionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceProfilesDetectionsRequest` | `amazon_macie/models/resource_profiles_detections_request.py` |
| `ResourceProfilesDetectionsRequestDict` | `amazon_macie/models/resource_profiles_detections_request.py` |
| `UpdateResourceProfileDetectionsErrorBody` | `amazon_macie/errors/update_resource_profile_detections_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

