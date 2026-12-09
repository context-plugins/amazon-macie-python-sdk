<!-- Generated file — do not edit; regenerated with the SDK. -->

# Admin — operations

Accessor: `client.admin` · Source: `amazon_macie/apis/admin.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.admin.describe_organization_configuration

- **Route**: `GET /admin/configuration`
- **Auth**: `sigv4`
- **Signature**: `def describe_organization_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DescribeOrganizationConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]`
- **Error**: `DescribeOrganizationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeOrganizationConfigurationResponse` | `amazon_macie/models/describe_organization_configuration_response.py` |
| `DescribeOrganizationConfigurationErrorBody` | `amazon_macie/errors/describe_organization_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.admin.disable_organization_admin_account

- **Route**: `DELETE /admin`
- **Auth**: `sigv4`
- **Signature**: `def disable_organization_admin_account(admin_account_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `admin_account_id`
- **Params**: `admin_account_id` — query `adminAccountId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisableOrganizationAdminAccountErrorBody]`
- **Error**: `DisableOrganizationAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisableOrganizationAdminAccountErrorBody` | `amazon_macie/errors/disable_organization_admin_account_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.admin.enable_organization_admin_account

- **Route**: `POST /admin`
- **Auth**: `sigv4`
- **Signature**: `def enable_organization_admin_account(*, body: AdminRequest | AdminRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], EnableOrganizationAdminAccountErrorBody]`
- **Error**: `EnableOrganizationAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AdminRequest` | `amazon_macie/models/admin_request.py` |
| `AdminRequestDict` | `amazon_macie/models/admin_request.py` |
| `EnableOrganizationAdminAccountErrorBody` | `amazon_macie/errors/enable_organization_admin_account_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.admin.list_organization_admin_accounts

- **Route**: `GET /admin`
- **Auth**: `sigv4`
- **Signature**: `def list_organization_admin_accounts(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListOrganizationAdminAccountsResponse`
- **Returns (raw)**: `ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]`
- **Error**: `ListOrganizationAdminAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListOrganizationAdminAccountsResponse` | `amazon_macie/models/list_organization_admin_accounts_response.py` |
| `ListOrganizationAdminAccountsErrorBody` | `amazon_macie/errors/list_organization_admin_accounts_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.admin.update_organization_configuration

- **Route**: `PATCH /admin/configuration`
- **Auth**: `sigv4`
- **Signature**: `def update_organization_configuration(*, body: AdminConfigurationRequest | AdminConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateOrganizationConfigurationErrorBody]`
- **Error**: `UpdateOrganizationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AdminConfigurationRequest` | `amazon_macie/models/admin_configuration_request.py` |
| `AdminConfigurationRequestDict` | `amazon_macie/models/admin_configuration_request.py` |
| `UpdateOrganizationConfigurationErrorBody` | `amazon_macie/errors/update_organization_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

