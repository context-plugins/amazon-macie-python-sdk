<!-- Generated file — do not edit; regenerated with the SDK. -->

# AutomatedDiscovery — operations

Accessor: `client.automated_discovery` · Source: `amazon_macie/apis/automated_discovery.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.automated_discovery.batch_update_automated_discovery_accounts

- **Route**: `PATCH /automated-discovery/accounts`
- **Auth**: `sigv4`
- **Signature**: `def batch_update_automated_discovery_accounts(*, body: AutomatedDiscoveryAccountsRequest | AutomatedDiscoveryAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchUpdateAutomatedDiscoveryAccountsResponse`
- **Returns (raw)**: `ApiResult[BatchUpdateAutomatedDiscoveryAccountsResponse, BatchUpdateAutomatedDiscoveryAccountsErrorBody]`
- **Error**: `BatchUpdateAutomatedDiscoveryAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedDiscoveryAccountsRequest` | `amazon_macie/models/automated_discovery_accounts_request.py` |
| `AutomatedDiscoveryAccountsRequestDict` | `amazon_macie/models/automated_discovery_accounts_request.py` |
| `BatchUpdateAutomatedDiscoveryAccountsResponse` | `amazon_macie/models/batch_update_automated_discovery_accounts_response.py` |
| `BatchUpdateAutomatedDiscoveryAccountsErrorBody` | `amazon_macie/errors/batch_update_automated_discovery_accounts_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.automated_discovery.get_automated_discovery_configuration

- **Route**: `GET /automated-discovery/configuration`
- **Auth**: `sigv4`
- **Signature**: `def get_automated_discovery_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetAutomatedDiscoveryConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetAutomatedDiscoveryConfigurationResponse, GetAutomatedDiscoveryConfigurationErrorBody]`
- **Error**: `GetAutomatedDiscoveryConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAutomatedDiscoveryConfigurationResponse` | `amazon_macie/models/get_automated_discovery_configuration_response.py` |
| `GetAutomatedDiscoveryConfigurationErrorBody` | `amazon_macie/errors/get_automated_discovery_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.automated_discovery.list_automated_discovery_accounts

- **Route**: `GET /automated-discovery/accounts`
- **Auth**: `sigv4`
- **Signature**: `def list_automated_discovery_accounts(*, account_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `account_ids` — query `accountIds` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAutomatedDiscoveryAccountsResponse`
- **Returns (raw)**: `ApiResult[ListAutomatedDiscoveryAccountsResponse, ListAutomatedDiscoveryAccountsErrorBody]`
- **Error**: `ListAutomatedDiscoveryAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAutomatedDiscoveryAccountsResponse` | `amazon_macie/models/list_automated_discovery_accounts_response.py` |
| `ListAutomatedDiscoveryAccountsErrorBody` | `amazon_macie/errors/list_automated_discovery_accounts_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.automated_discovery.update_automated_discovery_configuration

- **Route**: `PUT /automated-discovery/configuration`
- **Auth**: `sigv4`
- **Signature**: `def update_automated_discovery_configuration(*, body: AutomatedDiscoveryConfigurationRequest | AutomatedDiscoveryConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateAutomatedDiscoveryConfigurationErrorBody]`
- **Error**: `UpdateAutomatedDiscoveryConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedDiscoveryConfigurationRequest` | `amazon_macie/models/automated_discovery_configuration_request.py` |
| `AutomatedDiscoveryConfigurationRequestDict` | `amazon_macie/models/automated_discovery_configuration_request.py` |
| `UpdateAutomatedDiscoveryConfigurationErrorBody` | `amazon_macie/errors/update_automated_discovery_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

