<!-- Generated file — do not edit; regenerated with the SDK. -->

# Invitations — operations

Accessor: `client.invitations` · Source: `amazon_macie/apis/invitations.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.invitations.accept_invitation

- **Route**: `POST /invitations/accept`
- **Auth**: `sigv4`
- **Signature**: `def accept_invitation(*, body: InvitationsAcceptRequest | InvitationsAcceptRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AcceptInvitationErrorBody]`
- **Error**: `AcceptInvitationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvitationsAcceptRequest` | `amazon_macie/models/invitations_accept_request.py` |
| `InvitationsAcceptRequestDict` | `amazon_macie/models/invitations_accept_request.py` |
| `AcceptInvitationErrorBody` | `amazon_macie/errors/accept_invitation_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.invitations.create_invitations

- **Route**: `POST /invitations`
- **Auth**: `sigv4`
- **Signature**: `def create_invitations(*, body: InvitationsRequest | InvitationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateInvitationsResponse`
- **Returns (raw)**: `ApiResult[CreateInvitationsResponse, CreateInvitationsErrorBody]`
- **Error**: `CreateInvitationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvitationsRequest` | `amazon_macie/models/invitations_request.py` |
| `InvitationsRequestDict` | `amazon_macie/models/invitations_request.py` |
| `CreateInvitationsResponse` | `amazon_macie/models/create_invitations_response.py` |
| `CreateInvitationsErrorBody` | `amazon_macie/errors/create_invitations_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.invitations.decline_invitations

- **Route**: `POST /invitations/decline`
- **Auth**: `sigv4`
- **Signature**: `def decline_invitations(*, body: InvitationsDeclineRequest | InvitationsDeclineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeclineInvitationsResponse`
- **Returns (raw)**: `ApiResult[DeclineInvitationsResponse, DeclineInvitationsErrorBody]`
- **Error**: `DeclineInvitationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvitationsDeclineRequest` | `amazon_macie/models/invitations_decline_request.py` |
| `InvitationsDeclineRequestDict` | `amazon_macie/models/invitations_decline_request.py` |
| `DeclineInvitationsResponse` | `amazon_macie/models/decline_invitations_response.py` |
| `DeclineInvitationsErrorBody` | `amazon_macie/errors/decline_invitations_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.invitations.delete_invitations

- **Route**: `POST /invitations/delete`
- **Auth**: `sigv4`
- **Signature**: `def delete_invitations(*, body: InvitationsDeleteRequest | InvitationsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteInvitationsResponse`
- **Returns (raw)**: `ApiResult[DeleteInvitationsResponse, DeleteInvitationsErrorBody]`
- **Error**: `DeleteInvitationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvitationsDeleteRequest` | `amazon_macie/models/invitations_delete_request.py` |
| `InvitationsDeleteRequestDict` | `amazon_macie/models/invitations_delete_request.py` |
| `DeleteInvitationsResponse` | `amazon_macie/models/delete_invitations_response.py` |
| `DeleteInvitationsErrorBody` | `amazon_macie/errors/delete_invitations_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.invitations.get_invitations_count

- **Route**: `GET /invitations/count`
- **Auth**: `sigv4`
- **Signature**: `def get_invitations_count(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetInvitationsCountResponse`
- **Returns (raw)**: `ApiResult[GetInvitationsCountResponse, GetInvitationsCountErrorBody]`
- **Error**: `GetInvitationsCountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInvitationsCountResponse` | `amazon_macie/models/get_invitations_count_response.py` |
| `GetInvitationsCountErrorBody` | `amazon_macie/errors/get_invitations_count_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

### client.invitations.list_invitations

- **Route**: `GET /invitations`
- **Auth**: `sigv4`
- **Signature**: `def list_invitations(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListInvitationsResponse`
- **Returns (raw)**: `ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]`
- **Error**: `ListInvitationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListInvitationsResponse` | `amazon_macie/models/list_invitations_response.py` |
| `ListInvitationsErrorBody` | `amazon_macie/errors/list_invitations_error.py` |
| `ValidationException` | `amazon_macie/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_macie/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_macie/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_macie/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_macie/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_macie/models/throttling_exception.py` |
| `InternalServerException` | `amazon_macie/models/internal_server_exception.py` |

