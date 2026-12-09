<!-- Generated file — do not edit; regenerated with the SDK. -->

# RevealConfigurationApi — operations

Accessor: `client.reveal_configuration_api` · Source: `amazon_macie/apis/reveal_configuration_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reveal_configuration_api.get_reveal_configuration

- **Route**: `GET /reveal-configuration`
- **Auth**: `sigv4`
- **Signature**: `def get_reveal_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetRevealConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetRevealConfigurationResponse, GetRevealConfigurationErrorBody]`
- **Error**: `GetRevealConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRevealConfigurationResponse` | `amazon_macie/models/get_reveal_configuration_response.py` |
| `GetRevealConfigurationErrorBody` | `amazon_macie/errors/get_reveal_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.reveal_configuration_api.update_reveal_configuration

- **Route**: `PUT /reveal-configuration`
- **Auth**: `sigv4`
- **Signature**: `def update_reveal_configuration(*, body: RevealConfigurationRequest | RevealConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateRevealConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateRevealConfigurationResponse, UpdateRevealConfigurationErrorBody]`
- **Error**: `UpdateRevealConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RevealConfigurationRequest` | `amazon_macie/models/reveal_configuration_request.py` |
| `RevealConfigurationRequestDict` | `amazon_macie/models/reveal_configuration_request.py` |
| `UpdateRevealConfigurationResponse` | `amazon_macie/models/update_reveal_configuration_response.py` |
| `UpdateRevealConfigurationErrorBody` | `amazon_macie/errors/update_reveal_configuration_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

