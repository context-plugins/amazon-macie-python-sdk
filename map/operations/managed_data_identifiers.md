<!-- Generated file — do not edit; regenerated with the SDK. -->

# ManagedDataIdentifiers — operations

Accessor: `client.managed_data_identifiers` · Source: `amazon_macie/apis/managed_data_identifiers.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.managed_data_identifiers.list_managed_data_identifiers

- **Route**: `POST /managed-data-identifiers/list`
- **Auth**: `sigv4`
- **Signature**: `def list_managed_data_identifiers(*, body: ManagedDataIdentifiersListRequest | ManagedDataIdentifiersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListManagedDataIdentifiersResponse`
- **Returns (raw)**: `ApiResult[ListManagedDataIdentifiersResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ManagedDataIdentifiersListRequest` | `amazon_macie/models/managed_data_identifiers_list_request.py` |
| `ManagedDataIdentifiersListRequestDict` | `amazon_macie/models/managed_data_identifiers_list_request.py` |
| `ListManagedDataIdentifiersResponse` | `amazon_macie/models/list_managed_data_identifiers_response.py` |

