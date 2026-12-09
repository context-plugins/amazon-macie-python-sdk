# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonMacieClient](amazon_macie/client.py)

## Admin

> Source: [Admin](amazon_macie/apis/admin.py)

<details>
<summary><code>def describe_organization_configuration(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the Amazon Macie configuration settings for an organization in Organizations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.describe_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigurationErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.describe_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[DescribeOrganizationConfigurationResponse](amazon_macie/models/describe_organization_configuration_response.py), [DescribeOrganizationConfigurationErrorBody](amazon_macie/errors/describe_organization_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeOrganizationConfigurationResponse](amazon_macie/models/describe_organization_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeOrganizationConfigurationErrorBody](amazon_macie/errors/describe_organization_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_organization_admin_account(admin_account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisableOrganizationAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables an account as the delegated Amazon Macie administrator account for an organization in Organizations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.disable_organization_admin_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationAdminAccountErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.disable_organization_admin_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>admin_account_id</code> | <code>str</code> | The Amazon Web Services account ID of the delegated Amazon Macie administrator account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [DisableOrganizationAdminAccountErrorBody](amazon_macie/errors/disable_organization_admin_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisableOrganizationAdminAccountErrorBody](amazon_macie/errors/disable_organization_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_organization_admin_account(*, body: AdminRequest | AdminRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], EnableOrganizationAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Designates an account as the delegated Amazon Macie administrator account for an organization in Organizations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.enable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationAdminAccountErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.enable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AdminRequest](amazon_macie/models/admin_request.py) \| [AdminRequestDict](amazon_macie/models/admin_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [EnableOrganizationAdminAccountErrorBody](amazon_macie/errors/enable_organization_admin_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[EnableOrganizationAdminAccountErrorBody](amazon_macie/errors/enable_organization_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_organization_admin_accounts(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the delegated Amazon Macie administrator account for an organization in Organizations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.list_organization_admin_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOrganizationAdminAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOrganizationAdminAccountsErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.list_organization_admin_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOrganizationAdminAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOrganizationAdminAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of items to include in each page of a paginated response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListOrganizationAdminAccountsResponse](amazon_macie/models/list_organization_admin_accounts_response.py), [ListOrganizationAdminAccountsErrorBody](amazon_macie/errors/list_organization_admin_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListOrganizationAdminAccountsResponse](amazon_macie/models/list_organization_admin_accounts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListOrganizationAdminAccountsErrorBody](amazon_macie/errors/list_organization_admin_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_organization_configuration(*, body: AdminConfigurationRequest | AdminConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateOrganizationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the Amazon Macie configuration settings for an organization in Organizations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.update_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfigurationErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.update_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AdminConfigurationRequest](amazon_macie/models/admin_configuration_request.py) \| [AdminConfigurationRequestDict](amazon_macie/models/admin_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateOrganizationConfigurationErrorBody](amazon_macie/errors/update_organization_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateOrganizationConfigurationErrorBody](amazon_macie/errors/update_organization_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Administrator

> Source: [Administrator](amazon_macie/apis/administrator.py)

<details>
<summary><code>def disassociate_from_administrator_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateFromAdministratorAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a member account from its Amazon Macie administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.administrator.with_raw_response.disassociate_from_administrator_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromAdministratorAccountErrorBody
```

**Async**

```python
result = await async_client.administrator.with_raw_response.disassociate_from_administrator_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromAdministratorAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateFromAdministratorAccountErrorBody](amazon_macie/errors/disassociate_from_administrator_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateFromAdministratorAccountErrorBody](amazon_macie/errors/disassociate_from_administrator_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_administrator_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAdministratorAccountResponse, GetAdministratorAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the Amazon Macie administrator account for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.administrator.with_raw_response.get_administrator_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAdministratorAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdministratorAccountErrorBody
```

**Async**

```python
result = await async_client.administrator.with_raw_response.get_administrator_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAdministratorAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdministratorAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetAdministratorAccountResponse](amazon_macie/models/get_administrator_account_response.py), [GetAdministratorAccountErrorBody](amazon_macie/errors/get_administrator_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAdministratorAccountResponse](amazon_macie/models/get_administrator_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAdministratorAccountErrorBody](amazon_macie/errors/get_administrator_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AllowLists

> Source: [AllowLists](amazon_macie/apis/allow_lists.py)

<details>
<summary><code>def create_allow_list(*, body: AllowListsRequest | AllowListsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAllowListResponse, CreateAllowListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and defines the settings for an allow list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.allow_lists.with_raw_response.create_allow_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAllowListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAllowListErrorBody
```

**Async**

```python
result = await async_client.allow_lists.with_raw_response.create_allow_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAllowListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAllowListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AllowListsRequest](amazon_macie/models/allow_lists_request.py) \| [AllowListsRequestDict](amazon_macie/models/allow_lists_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[CreateAllowListResponse](amazon_macie/models/create_allow_list_response.py), [CreateAllowListErrorBody](amazon_macie/errors/create_allow_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAllowListResponse](amazon_macie/models/create_allow_list_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAllowListErrorBody](amazon_macie/errors/create_allow_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_allow_list(id_: str, *, ignore_job_checks: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAllowListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an allow list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.allow_lists.with_raw_response.delete_allow_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAllowListErrorBody
```

**Async**

```python
result = await async_client.allow_lists.with_raw_response.delete_allow_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAllowListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>ignore_job_checks</code> | <code>str \| None</code> | Specifies whether to force deletion of the allow list, even if active classification jobs are configured to use the list. When you try to delete an allow list, Amazon Macie checks for classification jobs that use the list and have a status other than COMPLETE or CANCELLED. By default, Macie rejects your request if any jobs meet these criteria. To skip these checks and delete the list, set this value to true. To delete the list only if no active jobs are configured to use it, set this value to false.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAllowListErrorBody](amazon_macie/errors/delete_allow_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAllowListErrorBody](amazon_macie/errors/delete_allow_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_allow_list(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAllowListResponse, GetAllowListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the settings and status of an allow list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.allow_lists.with_raw_response.get_allow_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAllowListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllowListErrorBody
```

**Async**

```python
result = await async_client.allow_lists.with_raw_response.get_allow_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAllowListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllowListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetAllowListResponse](amazon_macie/models/get_allow_list_response.py), [GetAllowListErrorBody](amazon_macie/errors/get_allow_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAllowListResponse](amazon_macie/models/get_allow_list_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAllowListErrorBody](amazon_macie/errors/get_allow_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_allow_lists(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAllowListsResponse, ListAllowListsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a subset of information about all the allow lists for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.allow_lists.with_raw_response.list_allow_lists()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAllowListsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAllowListsErrorBody
```

**Async**

```python
result = await async_client.allow_lists.with_raw_response.list_allow_lists()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAllowListsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAllowListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of items to include in each page of a paginated response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListAllowListsResponse](amazon_macie/models/list_allow_lists_response.py), [ListAllowListsErrorBody](amazon_macie/errors/list_allow_lists_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAllowListsResponse](amazon_macie/models/list_allow_lists_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAllowListsErrorBody](amazon_macie/errors/list_allow_lists_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_allow_list(id_: str, *, body: AllowListsRequestUpdateAllowList | AllowListsRequestUpdateAllowListDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAllowListResponse, UpdateAllowListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the settings for an allow list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.allow_lists.with_raw_response.update_allow_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAllowListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAllowListErrorBody
```

**Async**

```python
result = await async_client.allow_lists.with_raw_response.update_allow_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAllowListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAllowListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>body</code> | <code>[AllowListsRequestUpdateAllowList](amazon_macie/models/allow_lists_request_update_allow_list.py) \| [AllowListsRequestUpdateAllowListDict](amazon_macie/models/allow_lists_request_update_allow_list.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[UpdateAllowListResponse](amazon_macie/models/update_allow_list_response.py), [UpdateAllowListErrorBody](amazon_macie/errors/update_allow_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAllowListResponse](amazon_macie/models/update_allow_list_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAllowListErrorBody](amazon_macie/errors/update_allow_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AutomatedDiscovery

> Source: [AutomatedDiscovery](amazon_macie/apis/automated_discovery.py)

<details>
<summary><code>def batch_update_automated_discovery_accounts(*, body: AutomatedDiscoveryAccountsRequest | AutomatedDiscoveryAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchUpdateAutomatedDiscoveryAccountsResponse, BatchUpdateAutomatedDiscoveryAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the status of automated sensitive data discovery for one or more accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automated_discovery.with_raw_response.batch_update_automated_discovery_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateAutomatedDiscoveryAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateAutomatedDiscoveryAccountsErrorBody
```

**Async**

```python
result = await async_client.automated_discovery.with_raw_response.batch_update_automated_discovery_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateAutomatedDiscoveryAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateAutomatedDiscoveryAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AutomatedDiscoveryAccountsRequest](amazon_macie/models/automated_discovery_accounts_request.py) \| [AutomatedDiscoveryAccountsRequestDict](amazon_macie/models/automated_discovery_accounts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[BatchUpdateAutomatedDiscoveryAccountsResponse](amazon_macie/models/batch_update_automated_discovery_accounts_response.py), [BatchUpdateAutomatedDiscoveryAccountsErrorBody](amazon_macie/errors/batch_update_automated_discovery_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchUpdateAutomatedDiscoveryAccountsResponse](amazon_macie/models/batch_update_automated_discovery_accounts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchUpdateAutomatedDiscoveryAccountsErrorBody](amazon_macie/errors/batch_update_automated_discovery_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_automated_discovery_configuration(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAutomatedDiscoveryConfigurationResponse, GetAutomatedDiscoveryConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the configuration settings and status of automated sensitive data discovery for an organization or standalone account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automated_discovery.with_raw_response.get_automated_discovery_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAutomatedDiscoveryConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutomatedDiscoveryConfigurationErrorBody
```

**Async**

```python
result = await async_client.automated_discovery.with_raw_response.get_automated_discovery_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAutomatedDiscoveryConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutomatedDiscoveryConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetAutomatedDiscoveryConfigurationResponse](amazon_macie/models/get_automated_discovery_configuration_response.py), [GetAutomatedDiscoveryConfigurationErrorBody](amazon_macie/errors/get_automated_discovery_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAutomatedDiscoveryConfigurationResponse](amazon_macie/models/get_automated_discovery_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAutomatedDiscoveryConfigurationErrorBody](amazon_macie/errors/get_automated_discovery_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_automated_discovery_accounts(*, account_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAutomatedDiscoveryAccountsResponse, ListAutomatedDiscoveryAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status of automated sensitive data discovery for one or more accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automated_discovery.with_raw_response.list_automated_discovery_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAutomatedDiscoveryAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomatedDiscoveryAccountsErrorBody
```

**Async**

```python
result = await async_client.automated_discovery.with_raw_response.list_automated_discovery_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAutomatedDiscoveryAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomatedDiscoveryAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_ids</code> | <code>list&#91;str&#93; \| None</code> | The Amazon Web Services account ID for each account, for as many as 50 accounts. To retrieve the status for multiple accounts, append the accountIds parameter and argument for each account, separated by an ampersand (&amp;). To retrieve the status for all the accounts in an organization, omit this parameter.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of items to include in each page of a paginated response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListAutomatedDiscoveryAccountsResponse](amazon_macie/models/list_automated_discovery_accounts_response.py), [ListAutomatedDiscoveryAccountsErrorBody](amazon_macie/errors/list_automated_discovery_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAutomatedDiscoveryAccountsResponse](amazon_macie/models/list_automated_discovery_accounts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAutomatedDiscoveryAccountsErrorBody](amazon_macie/errors/list_automated_discovery_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_automated_discovery_configuration(*, body: AutomatedDiscoveryConfigurationRequest | AutomatedDiscoveryConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateAutomatedDiscoveryConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the configuration settings and status of automated sensitive data discovery for an organization or standalone account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automated_discovery.with_raw_response.update_automated_discovery_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAutomatedDiscoveryConfigurationErrorBody
```

**Async**

```python
result = await async_client.automated_discovery.with_raw_response.update_automated_discovery_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAutomatedDiscoveryConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AutomatedDiscoveryConfigurationRequest](amazon_macie/models/automated_discovery_configuration_request.py) \| [AutomatedDiscoveryConfigurationRequestDict](amazon_macie/models/automated_discovery_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateAutomatedDiscoveryConfigurationErrorBody](amazon_macie/errors/update_automated_discovery_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAutomatedDiscoveryConfigurationErrorBody](amazon_macie/errors/update_automated_discovery_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ClassificationExportConfigurationApi

> Source: [ClassificationExportConfigurationApi](amazon_macie/apis/classification_export_configuration_api.py)

<details>
<summary><code>def get_classification_export_configuration(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetClassificationExportConfigurationResponse, GetClassificationExportConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the configuration settings for storing data classification results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.classification_export_configuration_api.with_raw_response.get_classification_export_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClassificationExportConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClassificationExportConfigurationErrorBody
```

**Async**

```python
result = await async_client.classification_export_configuration_api.with_raw_response.get_classification_export_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClassificationExportConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClassificationExportConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetClassificationExportConfigurationResponse](amazon_macie/models/get_classification_export_configuration_response.py), [GetClassificationExportConfigurationErrorBody](amazon_macie/errors/get_classification_export_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetClassificationExportConfigurationResponse](amazon_macie/models/get_classification_export_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetClassificationExportConfigurationErrorBody](amazon_macie/errors/get_classification_export_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_classification_export_configuration(*, body: ClassificationExportConfigurationRequest | ClassificationExportConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutClassificationExportConfigurationResponse, PutClassificationExportConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates the configuration settings for storing data classification results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.classification_export_configuration_api.with_raw_response.put_classification_export_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutClassificationExportConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutClassificationExportConfigurationErrorBody
```

**Async**

```python
result = await async_client.classification_export_configuration_api.with_raw_response.put_classification_export_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutClassificationExportConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutClassificationExportConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ClassificationExportConfigurationRequest](amazon_macie/models/classification_export_configuration_request.py) \| [ClassificationExportConfigurationRequestDict](amazon_macie/models/classification_export_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[PutClassificationExportConfigurationResponse](amazon_macie/models/put_classification_export_configuration_response.py), [PutClassificationExportConfigurationErrorBody](amazon_macie/errors/put_classification_export_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutClassificationExportConfigurationResponse](amazon_macie/models/put_classification_export_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutClassificationExportConfigurationErrorBody](amazon_macie/errors/put_classification_export_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ClassificationScopes

> Source: [ClassificationScopes](amazon_macie/apis/classification_scopes.py)

<details>
<summary><code>def get_classification_scope(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetClassificationScopeResponse, GetClassificationScopeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the classification scope settings for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.classification_scopes.with_raw_response.get_classification_scope("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClassificationScopeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClassificationScopeErrorBody
```

**Async**

```python
result = await async_client.classification_scopes.with_raw_response.get_classification_scope("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClassificationScopeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClassificationScopeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetClassificationScopeResponse](amazon_macie/models/get_classification_scope_response.py), [GetClassificationScopeErrorBody](amazon_macie/errors/get_classification_scope_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetClassificationScopeResponse](amazon_macie/models/get_classification_scope_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetClassificationScopeErrorBody](amazon_macie/errors/get_classification_scope_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_classification_scopes(*, name: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListClassificationScopesResponse, ListClassificationScopesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a subset of information about the classification scope for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.classification_scopes.with_raw_response.list_classification_scopes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClassificationScopesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClassificationScopesErrorBody
```

**Async**

```python
result = await async_client.classification_scopes.with_raw_response.list_classification_scopes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClassificationScopesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClassificationScopesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str \| None</code> | The name of the classification scope to retrieve the unique identifier for.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListClassificationScopesResponse](amazon_macie/models/list_classification_scopes_response.py), [ListClassificationScopesErrorBody](amazon_macie/errors/list_classification_scopes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListClassificationScopesResponse](amazon_macie/models/list_classification_scopes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListClassificationScopesErrorBody](amazon_macie/errors/list_classification_scopes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_classification_scope(id_: str, *, body: ClassificationScopesRequest | ClassificationScopesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateClassificationScopeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the classification scope settings for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.classification_scopes.with_raw_response.update_classification_scope("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClassificationScopeErrorBody
```

**Async**

```python
result = await async_client.classification_scopes.with_raw_response.update_classification_scope("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClassificationScopeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>body</code> | <code>[ClassificationScopesRequest](amazon_macie/models/classification_scopes_request.py) \| [ClassificationScopesRequestDict](amazon_macie/models/classification_scopes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateClassificationScopeErrorBody](amazon_macie/errors/update_classification_scope_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateClassificationScopeErrorBody](amazon_macie/errors/update_classification_scope_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomDataIdentifiersApi

> Source: [CustomDataIdentifiersApi](amazon_macie/apis/custom_data_identifiers_api.py)

<details>
<summary><code>def batch_get_custom_data_identifiers(*, body: CustomDataIdentifiersGetRequest | CustomDataIdentifiersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetCustomDataIdentifiersResponse, BatchGetCustomDataIdentifiersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about one or more custom data identifiers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_identifiers_api.with_raw_response.batch_get_custom_data_identifiers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetCustomDataIdentifiersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCustomDataIdentifiersErrorBody
```

**Async**

```python
result = await async_client.custom_data_identifiers_api.with_raw_response.batch_get_custom_data_identifiers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetCustomDataIdentifiersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCustomDataIdentifiersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomDataIdentifiersGetRequest](amazon_macie/models/custom_data_identifiers_get_request.py) \| [CustomDataIdentifiersGetRequestDict](amazon_macie/models/custom_data_identifiers_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[BatchGetCustomDataIdentifiersResponse](amazon_macie/models/batch_get_custom_data_identifiers_response.py), [BatchGetCustomDataIdentifiersErrorBody](amazon_macie/errors/batch_get_custom_data_identifiers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetCustomDataIdentifiersResponse](amazon_macie/models/batch_get_custom_data_identifiers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetCustomDataIdentifiersErrorBody](amazon_macie/errors/batch_get_custom_data_identifiers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_custom_data_identifier(*, body: CustomDataIdentifiersRequest | CustomDataIdentifiersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCustomDataIdentifierResponse, CreateCustomDataIdentifierErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and defines the criteria and other settings for a custom data identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_identifiers_api.with_raw_response.create_custom_data_identifier()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCustomDataIdentifierResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomDataIdentifierErrorBody
```

**Async**

```python
result = await async_client.custom_data_identifiers_api.with_raw_response.create_custom_data_identifier()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCustomDataIdentifierResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomDataIdentifierErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomDataIdentifiersRequest](amazon_macie/models/custom_data_identifiers_request.py) \| [CustomDataIdentifiersRequestDict](amazon_macie/models/custom_data_identifiers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[CreateCustomDataIdentifierResponse](amazon_macie/models/create_custom_data_identifier_response.py), [CreateCustomDataIdentifierErrorBody](amazon_macie/errors/create_custom_data_identifier_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCustomDataIdentifierResponse](amazon_macie/models/create_custom_data_identifier_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCustomDataIdentifierErrorBody](amazon_macie/errors/create_custom_data_identifier_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_custom_data_identifier(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteCustomDataIdentifierErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Soft deletes a custom data identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_identifiers_api.with_raw_response.delete_custom_data_identifier("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomDataIdentifierErrorBody
```

**Async**

```python
result = await async_client.custom_data_identifiers_api.with_raw_response.delete_custom_data_identifier(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomDataIdentifierErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteCustomDataIdentifierErrorBody](amazon_macie/errors/delete_custom_data_identifier_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCustomDataIdentifierErrorBody](amazon_macie/errors/delete_custom_data_identifier_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_custom_data_identifier(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCustomDataIdentifierResponse, GetCustomDataIdentifierErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the criteria and other settings for a custom data identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_identifiers_api.with_raw_response.get_custom_data_identifier("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomDataIdentifierResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDataIdentifierErrorBody
```

**Async**

```python
result = await async_client.custom_data_identifiers_api.with_raw_response.get_custom_data_identifier(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomDataIdentifierResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDataIdentifierErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetCustomDataIdentifierResponse](amazon_macie/models/get_custom_data_identifier_response.py), [GetCustomDataIdentifierErrorBody](amazon_macie/errors/get_custom_data_identifier_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCustomDataIdentifierResponse](amazon_macie/models/get_custom_data_identifier_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCustomDataIdentifierErrorBody](amazon_macie/errors/get_custom_data_identifier_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_custom_data_identifiers(*, body: CustomDataIdentifiersListRequest | CustomDataIdentifiersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCustomDataIdentifiersResponse, ListCustomDataIdentifiersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a subset of information about the custom data identifiers for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_identifiers_api.with_raw_response.list_custom_data_identifiers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomDataIdentifiersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDataIdentifiersErrorBody
```

**Async**

```python
result = await async_client.custom_data_identifiers_api.with_raw_response.list_custom_data_identifiers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomDataIdentifiersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDataIdentifiersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomDataIdentifiersListRequest](amazon_macie/models/custom_data_identifiers_list_request.py) \| [CustomDataIdentifiersListRequestDict](amazon_macie/models/custom_data_identifiers_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListCustomDataIdentifiersResponse](amazon_macie/models/list_custom_data_identifiers_response.py), [ListCustomDataIdentifiersErrorBody](amazon_macie/errors/list_custom_data_identifiers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCustomDataIdentifiersResponse](amazon_macie/models/list_custom_data_identifiers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCustomDataIdentifiersErrorBody](amazon_macie/errors/list_custom_data_identifiers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_custom_data_identifier(*, body: CustomDataIdentifiersTestRequest | CustomDataIdentifiersTestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TestCustomDataIdentifierResponse, TestCustomDataIdentifierErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tests criteria for a custom data identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_identifiers_api.with_raw_response.test_custom_data_identifier()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestCustomDataIdentifierResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestCustomDataIdentifierErrorBody
```

**Async**

```python
result = await async_client.custom_data_identifiers_api.with_raw_response.test_custom_data_identifier()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestCustomDataIdentifierResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestCustomDataIdentifierErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomDataIdentifiersTestRequest](amazon_macie/models/custom_data_identifiers_test_request.py) \| [CustomDataIdentifiersTestRequestDict](amazon_macie/models/custom_data_identifiers_test_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[TestCustomDataIdentifierResponse](amazon_macie/models/test_custom_data_identifier_response.py), [TestCustomDataIdentifierErrorBody](amazon_macie/errors/test_custom_data_identifier_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TestCustomDataIdentifierResponse](amazon_macie/models/test_custom_data_identifier_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[TestCustomDataIdentifierErrorBody](amazon_macie/errors/test_custom_data_identifier_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataSources

> Source: [DataSources](amazon_macie/apis/data_sources.py)

<details>
<summary><code>def describe_buckets(*, body: DatasourcesS3Request | DatasourcesS3RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeBucketsResponse, DescribeBucketsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves (queries) statistical data and other information about one or more S3 buckets that Amazon Macie monitors and analyzes for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.describe_buckets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeBucketsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBucketsErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.describe_buckets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeBucketsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBucketsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DatasourcesS3Request](amazon_macie/models/datasources_s3_request.py) \| [DatasourcesS3RequestDict](amazon_macie/models/datasources_s3_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[DescribeBucketsResponse](amazon_macie/models/describe_buckets_response.py), [DescribeBucketsErrorBody](amazon_macie/errors/describe_buckets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeBucketsResponse](amazon_macie/models/describe_buckets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeBucketsErrorBody](amazon_macie/errors/describe_buckets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_bucket_statistics(*, body: DatasourcesS3StatisticsRequest | DatasourcesS3StatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBucketStatisticsResponse, GetBucketStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves (queries) aggregated statistical data about all the S3 buckets that Amazon Macie monitors and analyzes for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.get_bucket_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBucketStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketStatisticsErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.get_bucket_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBucketStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DatasourcesS3StatisticsRequest](amazon_macie/models/datasources_s3_statistics_request.py) \| [DatasourcesS3StatisticsRequestDict](amazon_macie/models/datasources_s3_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetBucketStatisticsResponse](amazon_macie/models/get_bucket_statistics_response.py), [GetBucketStatisticsErrorBody](amazon_macie/errors/get_bucket_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBucketStatisticsResponse](amazon_macie/models/get_bucket_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBucketStatisticsErrorBody](amazon_macie/errors/get_bucket_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_resources(*, body: DatasourcesSearchResourcesRequest | DatasourcesSearchResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchResourcesResponse, SearchResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves (queries) statistical data and other information about Amazon Web Services resources that Amazon Macie monitors and analyzes for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.search_resources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchResourcesErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.search_resources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DatasourcesSearchResourcesRequest](amazon_macie/models/datasources_search_resources_request.py) \| [DatasourcesSearchResourcesRequestDict](amazon_macie/models/datasources_search_resources_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[SearchResourcesResponse](amazon_macie/models/search_resources_response.py), [SearchResourcesErrorBody](amazon_macie/errors/search_resources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchResourcesResponse](amazon_macie/models/search_resources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchResourcesErrorBody](amazon_macie/errors/search_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Findings

> Source: [Findings](amazon_macie/apis/findings.py)

<details>
<summary><code>def create_sample_findings(*, body: FindingsSampleRequest | FindingsSampleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CreateSampleFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates sample findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.create_sample_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSampleFindingsErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.create_sample_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSampleFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingsSampleRequest](amazon_macie/models/findings_sample_request.py) \| [FindingsSampleRequestDict](amazon_macie/models/findings_sample_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [CreateSampleFindingsErrorBody](amazon_macie/errors/create_sample_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CreateSampleFindingsErrorBody](amazon_macie/errors/create_sample_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_finding_statistics(*, body: FindingsStatisticsRequest | FindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingStatisticsResponse, GetFindingStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves (queries) aggregated statistical data about findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.get_finding_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingStatisticsErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.get_finding_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingsStatisticsRequest](amazon_macie/models/findings_statistics_request.py) \| [FindingsStatisticsRequestDict](amazon_macie/models/findings_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetFindingStatisticsResponse](amazon_macie/models/get_finding_statistics_response.py), [GetFindingStatisticsErrorBody](amazon_macie/errors/get_finding_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingStatisticsResponse](amazon_macie/models/get_finding_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingStatisticsErrorBody](amazon_macie/errors/get_finding_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_findings(*, body: FindingsDescribeRequest | FindingsDescribeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsResponse, GetFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the details of one or more findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.get_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.get_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingsDescribeRequest](amazon_macie/models/findings_describe_request.py) \| [FindingsDescribeRequestDict](amazon_macie/models/findings_describe_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetFindingsResponse](amazon_macie/models/get_findings_response.py), [GetFindingsErrorBody](amazon_macie/errors/get_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsResponse](amazon_macie/models/get_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsErrorBody](amazon_macie/errors/get_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sensitive_data_occurrences(finding_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSensitiveDataOccurrencesResponse, GetSensitiveDataOccurrencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves occurrences of sensitive data reported by a finding.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.get_sensitive_data_occurrences("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSensitiveDataOccurrencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSensitiveDataOccurrencesErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.get_sensitive_data_occurrences("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSensitiveDataOccurrencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSensitiveDataOccurrencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>finding_id</code> | <code>str</code> | The unique identifier for the finding. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetSensitiveDataOccurrencesResponse](amazon_macie/models/get_sensitive_data_occurrences_response.py), [GetSensitiveDataOccurrencesErrorBody](amazon_macie/errors/get_sensitive_data_occurrences_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSensitiveDataOccurrencesResponse](amazon_macie/models/get_sensitive_data_occurrences_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSensitiveDataOccurrencesErrorBody](amazon_macie/errors/get_sensitive_data_occurrences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 422 | <code>[UnprocessableEntityException](amazon_macie/models/unprocessable_entity_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sensitive_data_occurrences_availability(finding_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSensitiveDataOccurrencesAvailabilityResponse, GetSensitiveDataOccurrencesAvailabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks whether occurrences of sensitive data can be retrieved for a finding.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.get_sensitive_data_occurrences_availability("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSensitiveDataOccurrencesAvailabilityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSensitiveDataOccurrencesAvailabilityErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.get_sensitive_data_occurrences_availability(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSensitiveDataOccurrencesAvailabilityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSensitiveDataOccurrencesAvailabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>finding_id</code> | <code>str</code> | The unique identifier for the finding. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetSensitiveDataOccurrencesAvailabilityResponse](amazon_macie/models/get_sensitive_data_occurrences_availability_response.py), [GetSensitiveDataOccurrencesAvailabilityErrorBody](amazon_macie/errors/get_sensitive_data_occurrences_availability_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSensitiveDataOccurrencesAvailabilityResponse](amazon_macie/models/get_sensitive_data_occurrences_availability_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSensitiveDataOccurrencesAvailabilityErrorBody](amazon_macie/errors/get_sensitive_data_occurrences_availability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_findings(*, body: FindingsRequest | FindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a subset of information about one or more findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.list_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.list_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingsRequest](amazon_macie/models/findings_request.py) \| [FindingsRequestDict](amazon_macie/models/findings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListFindingsResponse](amazon_macie/models/list_findings_response.py), [ListFindingsErrorBody](amazon_macie/errors/list_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFindingsResponse](amazon_macie/models/list_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFindingsErrorBody](amazon_macie/errors/list_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## FindingsPublicationConfiguration

> Source: [FindingsPublicationConfiguration](amazon_macie/apis/findings_publication_configuration.py)

<details>
<summary><code>def get_findings_publication_configuration(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsPublicationConfigurationResponse, GetFindingsPublicationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the configuration settings for publishing findings to Security Hub.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings_publication_configuration.with_raw_response.get_findings_publication_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsPublicationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsPublicationConfigurationErrorBody
```

**Async**

```python
result = await async_client.findings_publication_configuration.with_raw_response.get_findings_publication_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsPublicationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsPublicationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetFindingsPublicationConfigurationResponse](amazon_macie/models/get_findings_publication_configuration_response.py), [GetFindingsPublicationConfigurationErrorBody](amazon_macie/errors/get_findings_publication_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsPublicationConfigurationResponse](amazon_macie/models/get_findings_publication_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsPublicationConfigurationErrorBody](amazon_macie/errors/get_findings_publication_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_findings_publication_configuration(*, body: FindingsPublicationConfigurationRequest | FindingsPublicationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PutFindingsPublicationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration settings for publishing findings to Security Hub.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings_publication_configuration.with_raw_response.put_findings_publication_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutFindingsPublicationConfigurationErrorBody
```

**Async**

```python
result = await async_client.findings_publication_configuration.with_raw_response.put_findings_publication_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutFindingsPublicationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingsPublicationConfigurationRequest](amazon_macie/models/findings_publication_configuration_request.py) \| [FindingsPublicationConfigurationRequestDict](amazon_macie/models/findings_publication_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [PutFindingsPublicationConfigurationErrorBody](amazon_macie/errors/put_findings_publication_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PutFindingsPublicationConfigurationErrorBody](amazon_macie/errors/put_findings_publication_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Findingsfilters

> Source: [Findingsfilters](amazon_macie/apis/findingsfilters.py)

<details>
<summary><code>def create_findings_filter(*, body: FindingsfiltersRequest | FindingsfiltersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFindingsFilterResponse, CreateFindingsFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and defines the criteria and other settings for a findings filter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findingsfilters.with_raw_response.create_findings_filter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFindingsFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFindingsFilterErrorBody
```

**Async**

```python
result = await async_client.findingsfilters.with_raw_response.create_findings_filter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFindingsFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFindingsFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingsfiltersRequest](amazon_macie/models/findingsfilters_request.py) \| [FindingsfiltersRequestDict](amazon_macie/models/findingsfilters_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[CreateFindingsFilterResponse](amazon_macie/models/create_findings_filter_response.py), [CreateFindingsFilterErrorBody](amazon_macie/errors/create_findings_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFindingsFilterResponse](amazon_macie/models/create_findings_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFindingsFilterErrorBody](amazon_macie/errors/create_findings_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_findings_filter(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteFindingsFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a findings filter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findingsfilters.with_raw_response.delete_findings_filter("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFindingsFilterErrorBody
```

**Async**

```python
result = await async_client.findingsfilters.with_raw_response.delete_findings_filter("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFindingsFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteFindingsFilterErrorBody](amazon_macie/errors/delete_findings_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFindingsFilterErrorBody](amazon_macie/errors/delete_findings_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_findings_filter(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsFilterResponse, GetFindingsFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the criteria and other settings for a findings filter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findingsfilters.with_raw_response.get_findings_filter("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsFilterErrorBody
```

**Async**

```python
result = await async_client.findingsfilters.with_raw_response.get_findings_filter("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetFindingsFilterResponse](amazon_macie/models/get_findings_filter_response.py), [GetFindingsFilterErrorBody](amazon_macie/errors/get_findings_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsFilterResponse](amazon_macie/models/get_findings_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsFilterErrorBody](amazon_macie/errors/get_findings_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_findings_filters(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFindingsFiltersResponse, ListFindingsFiltersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a subset of information about all the findings filters for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findingsfilters.with_raw_response.list_findings_filters()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsFiltersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsFiltersErrorBody
```

**Async**

```python
result = await async_client.findingsfilters.with_raw_response.list_findings_filters()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsFiltersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsFiltersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of items to include in each page of a paginated response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListFindingsFiltersResponse](amazon_macie/models/list_findings_filters_response.py), [ListFindingsFiltersErrorBody](amazon_macie/errors/list_findings_filters_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFindingsFiltersResponse](amazon_macie/models/list_findings_filters_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFindingsFiltersErrorBody](amazon_macie/errors/list_findings_filters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_findings_filter(id_: str, *, body: FindingsfiltersRequestUpdateFindingsFilter | FindingsfiltersRequestUpdateFindingsFilterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateFindingsFilterResponse, UpdateFindingsFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the criteria and other settings for a findings filter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findingsfilters.with_raw_response.update_findings_filter("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFindingsFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFindingsFilterErrorBody
```

**Async**

```python
result = await async_client.findingsfilters.with_raw_response.update_findings_filter("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFindingsFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFindingsFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>body</code> | <code>[FindingsfiltersRequestUpdateFindingsFilter](amazon_macie/models/findingsfilters_request_update_findings_filter.py) \| [FindingsfiltersRequestUpdateFindingsFilterDict](amazon_macie/models/findingsfilters_request_update_findings_filter.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[UpdateFindingsFilterResponse](amazon_macie/models/update_findings_filter_response.py), [UpdateFindingsFilterErrorBody](amazon_macie/errors/update_findings_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateFindingsFilterResponse](amazon_macie/models/update_findings_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFindingsFilterErrorBody](amazon_macie/errors/update_findings_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Invitations

> Source: [Invitations](amazon_macie/apis/invitations.py)

<details>
<summary><code>def accept_invitation(*, body: InvitationsAcceptRequest | InvitationsAcceptRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AcceptInvitationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts an Amazon Macie membership invitation that was received from a specific account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitations.with_raw_response.accept_invitation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInvitationErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.accept_invitation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInvitationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvitationsAcceptRequest](amazon_macie/models/invitations_accept_request.py) \| [InvitationsAcceptRequestDict](amazon_macie/models/invitations_accept_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [AcceptInvitationErrorBody](amazon_macie/errors/accept_invitation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AcceptInvitationErrorBody](amazon_macie/errors/accept_invitation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_invitations(*, body: InvitationsRequest | InvitationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateInvitationsResponse, CreateInvitationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends an Amazon Macie membership invitation to one or more accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitations.with_raw_response.create_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInvitationsErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.create_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInvitationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvitationsRequest](amazon_macie/models/invitations_request.py) \| [InvitationsRequestDict](amazon_macie/models/invitations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[CreateInvitationsResponse](amazon_macie/models/create_invitations_response.py), [CreateInvitationsErrorBody](amazon_macie/errors/create_invitations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateInvitationsResponse](amazon_macie/models/create_invitations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateInvitationsErrorBody](amazon_macie/errors/create_invitations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def decline_invitations(*, body: InvitationsDeclineRequest | InvitationsDeclineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeclineInvitationsResponse, DeclineInvitationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Declines Amazon Macie membership invitations that were received from specific accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitations.with_raw_response.decline_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeclineInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeclineInvitationsErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.decline_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeclineInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeclineInvitationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvitationsDeclineRequest](amazon_macie/models/invitations_decline_request.py) \| [InvitationsDeclineRequestDict](amazon_macie/models/invitations_decline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[DeclineInvitationsResponse](amazon_macie/models/decline_invitations_response.py), [DeclineInvitationsErrorBody](amazon_macie/errors/decline_invitations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeclineInvitationsResponse](amazon_macie/models/decline_invitations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeclineInvitationsErrorBody](amazon_macie/errors/decline_invitations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_invitations(*, body: InvitationsDeleteRequest | InvitationsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteInvitationsResponse, DeleteInvitationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes Amazon Macie membership invitations that were received from specific accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitations.with_raw_response.delete_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInvitationsErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.delete_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInvitationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvitationsDeleteRequest](amazon_macie/models/invitations_delete_request.py) \| [InvitationsDeleteRequestDict](amazon_macie/models/invitations_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[DeleteInvitationsResponse](amazon_macie/models/delete_invitations_response.py), [DeleteInvitationsErrorBody](amazon_macie/errors/delete_invitations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteInvitationsResponse](amazon_macie/models/delete_invitations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteInvitationsErrorBody](amazon_macie/errors/delete_invitations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_invitations_count(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetInvitationsCountResponse, GetInvitationsCountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the count of Amazon Macie membership invitations that were received by an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitations.with_raw_response.get_invitations_count()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInvitationsCountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvitationsCountErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.get_invitations_count()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInvitationsCountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvitationsCountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetInvitationsCountResponse](amazon_macie/models/get_invitations_count_response.py), [GetInvitationsCountErrorBody](amazon_macie/errors/get_invitations_count_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetInvitationsCountResponse](amazon_macie/models/get_invitations_count_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetInvitationsCountErrorBody](amazon_macie/errors/get_invitations_count_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_invitations(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about Amazon Macie membership invitations that were received by an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitations.with_raw_response.list_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvitationsErrorBody
```

**Async**

```python
result = await async_client.invitations.with_raw_response.list_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvitationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of items to include in each page of a paginated response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListInvitationsResponse](amazon_macie/models/list_invitations_response.py), [ListInvitationsErrorBody](amazon_macie/errors/list_invitations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInvitationsResponse](amazon_macie/models/list_invitations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInvitationsErrorBody](amazon_macie/errors/list_invitations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobs

> Source: [Jobs](amazon_macie/apis/jobs.py)

<details>
<summary><code>def create_classification_job(*, body: JobsRequest | JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateClassificationJobResponse, CreateClassificationJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and defines the settings for a classification job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.create_classification_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateClassificationJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClassificationJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.create_classification_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateClassificationJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClassificationJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[JobsRequest](amazon_macie/models/jobs_request.py) \| [JobsRequestDict](amazon_macie/models/jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[CreateClassificationJobResponse](amazon_macie/models/create_classification_job_response.py), [CreateClassificationJobErrorBody](amazon_macie/errors/create_classification_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateClassificationJobResponse](amazon_macie/models/create_classification_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateClassificationJobErrorBody](amazon_macie/errors/create_classification_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_classification_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeClassificationJobResponse, DescribeClassificationJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status and settings for a classification job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.describe_classification_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeClassificationJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClassificationJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.describe_classification_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeClassificationJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClassificationJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier for the classification job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[DescribeClassificationJobResponse](amazon_macie/models/describe_classification_job_response.py), [DescribeClassificationJobErrorBody](amazon_macie/errors/describe_classification_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeClassificationJobResponse](amazon_macie/models/describe_classification_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeClassificationJobErrorBody](amazon_macie/errors/describe_classification_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_classification_jobs(*, body: JobsListRequest | JobsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListClassificationJobsResponse, ListClassificationJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a subset of information about one or more classification jobs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.list_classification_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClassificationJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClassificationJobsErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.list_classification_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClassificationJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClassificationJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[JobsListRequest](amazon_macie/models/jobs_list_request.py) \| [JobsListRequestDict](amazon_macie/models/jobs_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListClassificationJobsResponse](amazon_macie/models/list_classification_jobs_response.py), [ListClassificationJobsErrorBody](amazon_macie/errors/list_classification_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListClassificationJobsResponse](amazon_macie/models/list_classification_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListClassificationJobsErrorBody](amazon_macie/errors/list_classification_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_classification_job(job_id: str, *, body: JobsRequestUpdateClassificationJob | JobsRequestUpdateClassificationJobDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateClassificationJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the status of a classification job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.update_classification_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClassificationJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.update_classification_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClassificationJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier for the classification job. |
| <code>body</code> | <code>[JobsRequestUpdateClassificationJob](amazon_macie/models/jobs_request_update_classification_job.py) \| [JobsRequestUpdateClassificationJobDict](amazon_macie/models/jobs_request_update_classification_job.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateClassificationJobErrorBody](amazon_macie/errors/update_classification_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateClassificationJobErrorBody](amazon_macie/errors/update_classification_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Macie

> Source: [Macie](amazon_macie/apis/macie.py)

<details>
<summary><code>def disable_macie(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisableMacieErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables Amazon Macie and deletes all settings and resources for a Macie account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.macie.with_raw_response.disable_macie()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableMacieErrorBody
```

**Async**

```python
result = await async_client.macie.with_raw_response.disable_macie()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableMacieErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [DisableMacieErrorBody](amazon_macie/errors/disable_macie_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisableMacieErrorBody](amazon_macie/errors/disable_macie_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_macie(*, body: MacieRequest | MacieRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], EnableMacieErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables Amazon Macie and specifies the configuration settings for a Macie account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.macie.with_raw_response.enable_macie()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableMacieErrorBody
```

**Async**

```python
result = await async_client.macie.with_raw_response.enable_macie()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableMacieErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MacieRequest](amazon_macie/models/macie_request.py) \| [MacieRequestDict](amazon_macie/models/macie_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [EnableMacieErrorBody](amazon_macie/errors/enable_macie_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[EnableMacieErrorBody](amazon_macie/errors/enable_macie_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_macie_session(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMacieSessionResponse, GetMacieSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status and configuration settings for an Amazon Macie account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.macie.with_raw_response.get_macie_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMacieSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMacieSessionErrorBody
```

**Async**

```python
result = await async_client.macie.with_raw_response.get_macie_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMacieSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMacieSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetMacieSessionResponse](amazon_macie/models/get_macie_session_response.py), [GetMacieSessionErrorBody](amazon_macie/errors/get_macie_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMacieSessionResponse](amazon_macie/models/get_macie_session_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMacieSessionErrorBody](amazon_macie/errors/get_macie_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_macie_session(*, body: MacieRequestUpdateMacieSession | MacieRequestUpdateMacieSessionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateMacieSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Suspends or re-enables Amazon Macie, or updates the configuration settings for a Macie account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.macie.with_raw_response.update_macie_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMacieSessionErrorBody
```

**Async**

```python
result = await async_client.macie.with_raw_response.update_macie_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMacieSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MacieRequestUpdateMacieSession](amazon_macie/models/macie_request_update_macie_session.py) \| [MacieRequestUpdateMacieSessionDict](amazon_macie/models/macie_request_update_macie_session.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateMacieSessionErrorBody](amazon_macie/errors/update_macie_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMacieSessionErrorBody](amazon_macie/errors/update_macie_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_member_session(id_: str, *, body: MacieMembersRequest | MacieMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateMemberSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables an Amazon Macie administrator to suspend or re-enable Macie for a member account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.macie.with_raw_response.update_member_session("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMemberSessionErrorBody
```

**Async**

```python
result = await async_client.macie.with_raw_response.update_member_session("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMemberSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>body</code> | <code>[MacieMembersRequest](amazon_macie/models/macie_members_request.py) \| [MacieMembersRequestDict](amazon_macie/models/macie_members_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateMemberSessionErrorBody](amazon_macie/errors/update_member_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMemberSessionErrorBody](amazon_macie/errors/update_member_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ManagedDataIdentifiers

> Source: [ManagedDataIdentifiers](amazon_macie/apis/managed_data_identifiers.py)

<details>
<summary><code>def list_managed_data_identifiers(*, body: ManagedDataIdentifiersListRequest | ManagedDataIdentifiersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListManagedDataIdentifiersResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about all the managed data identifiers that Amazon Macie currently provides.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.managed_data_identifiers.with_raw_response.list_managed_data_identifiers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListManagedDataIdentifiersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.managed_data_identifiers.with_raw_response.list_managed_data_identifiers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListManagedDataIdentifiersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ManagedDataIdentifiersListRequest](amazon_macie/models/managed_data_identifiers_list_request.py) \| [ManagedDataIdentifiersListRequestDict](amazon_macie/models/managed_data_identifiers_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListManagedDataIdentifiersResponse](amazon_macie/models/list_managed_data_identifiers_response.py), [RawError](amazon_macie/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListManagedDataIdentifiersResponse](amazon_macie/models/list_managed_data_identifiers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_macie/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Master

> Source: [Master](amazon_macie/apis/master.py)

<details>
<summary><code>def disassociate_from_master_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateFromMasterAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

(Deprecated) Disassociates a member account from its Amazon Macie administrator account. This operation has been replaced by the DisassociateFromAdministratorAccount operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.master.with_raw_response.disassociate_from_master_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromMasterAccountErrorBody
```

**Async**

```python
result = await async_client.master.with_raw_response.disassociate_from_master_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromMasterAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateFromMasterAccountErrorBody](amazon_macie/errors/disassociate_from_master_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateFromMasterAccountErrorBody](amazon_macie/errors/disassociate_from_master_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_master_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMasterAccountResponse, GetMasterAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

(Deprecated) Retrieves information about the Amazon Macie administrator account for an account. This operation has been replaced by the GetAdministratorAccount operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.master.with_raw_response.get_master_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMasterAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMasterAccountErrorBody
```

**Async**

```python
result = await async_client.master.with_raw_response.get_master_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMasterAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMasterAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetMasterAccountResponse](amazon_macie/models/get_master_account_response.py), [GetMasterAccountErrorBody](amazon_macie/errors/get_master_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMasterAccountResponse](amazon_macie/models/get_master_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMasterAccountErrorBody](amazon_macie/errors/get_master_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Members

> Source: [Members](amazon_macie/apis/members.py)

<details>
<summary><code>def create_member(*, body: MembersRequest | MembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMemberResponse, CreateMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates an account with an Amazon Macie administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.members.with_raw_response.create_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMemberErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.create_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MembersRequest](amazon_macie/models/members_request.py) \| [MembersRequestDict](amazon_macie/models/members_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[CreateMemberResponse](amazon_macie/models/create_member_response.py), [CreateMemberErrorBody](amazon_macie/errors/create_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMemberResponse](amazon_macie/models/create_member_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMemberErrorBody](amazon_macie/errors/create_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_member(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the association between an Amazon Macie administrator account and an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.members.with_raw_response.delete_member("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMemberErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.delete_member("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteMemberErrorBody](amazon_macie/errors/delete_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMemberErrorBody](amazon_macie/errors/delete_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_member(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates an Amazon Macie administrator account from a member account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.members.with_raw_response.disassociate_member("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMemberErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.disassociate_member("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateMemberErrorBody](amazon_macie/errors/disassociate_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateMemberErrorBody](amazon_macie/errors/disassociate_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_member(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMemberResponse, GetMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an account that's associated with an Amazon Macie administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.members.with_raw_response.get_member("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMemberErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.get_member("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetMemberResponse](amazon_macie/models/get_member_response.py), [GetMemberErrorBody](amazon_macie/errors/get_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMemberResponse](amazon_macie/models/get_member_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMemberErrorBody](amazon_macie/errors/get_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_members(*, max_results: int | None = None, next_token: str | None = None, only_associated: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMembersResponse, ListMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the accounts that are associated with an Amazon Macie administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.members.with_raw_response.list_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.list_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of items to include in each page of a paginated response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>only_associated</code> | <code>str \| None</code> | Specifies which accounts to include in the response, based on the status of an account's relationship with the administrator account. By default, the response includes only current member accounts. To include all accounts, set this value to false.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListMembersResponse](amazon_macie/models/list_members_response.py), [ListMembersErrorBody](amazon_macie/errors/list_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMembersResponse](amazon_macie/models/list_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMembersErrorBody](amazon_macie/errors/list_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourceProfiles

> Source: [ResourceProfiles](amazon_macie/apis/resource_profiles.py)

<details>
<summary><code>def get_resource_profile(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetResourceProfileResponse, GetResourceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves (queries) sensitive data discovery statistics and the sensitivity score for an S3 bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_profiles.with_raw_response.get_resource_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourceProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceProfileErrorBody
```

**Async**

```python
result = await async_client.resource_profiles.with_raw_response.get_resource_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourceProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetResourceProfileResponse](amazon_macie/models/get_resource_profile_response.py), [GetResourceProfileErrorBody](amazon_macie/errors/get_resource_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetResourceProfileResponse](amazon_macie/models/get_resource_profile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetResourceProfileErrorBody](amazon_macie/errors/get_resource_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_profile_artifacts(resource_arn: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListResourceProfileArtifactsResponse, ListResourceProfileArtifactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about objects that Amazon Macie selected from an S3 bucket for automated sensitive data discovery.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_profiles.with_raw_response.list_resource_profile_artifacts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourceProfileArtifactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceProfileArtifactsErrorBody
```

**Async**

```python
result = await async_client.resource_profiles.with_raw_response.list_resource_profile_artifacts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourceProfileArtifactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceProfileArtifactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListResourceProfileArtifactsResponse](amazon_macie/models/list_resource_profile_artifacts_response.py), [ListResourceProfileArtifactsErrorBody](amazon_macie/errors/list_resource_profile_artifacts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListResourceProfileArtifactsResponse](amazon_macie/models/list_resource_profile_artifacts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListResourceProfileArtifactsErrorBody](amazon_macie/errors/list_resource_profile_artifacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_profile_detections(resource_arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListResourceProfileDetectionsResponse, ListResourceProfileDetectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the types and amount of sensitive data that Amazon Macie found in an S3 bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_profiles.with_raw_response.list_resource_profile_detections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourceProfileDetectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceProfileDetectionsErrorBody
```

**Async**

```python
result = await async_client.resource_profiles.with_raw_response.list_resource_profile_detections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourceProfileDetectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceProfileDetectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of items to include in each page of a paginated response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListResourceProfileDetectionsResponse](amazon_macie/models/list_resource_profile_detections_response.py), [ListResourceProfileDetectionsErrorBody](amazon_macie/errors/list_resource_profile_detections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListResourceProfileDetectionsResponse](amazon_macie/models/list_resource_profile_detections_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListResourceProfileDetectionsErrorBody](amazon_macie/errors/list_resource_profile_detections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_resource_profile(resource_arn: str, *, body: ResourceProfilesRequest | ResourceProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateResourceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the sensitivity score for an S3 bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_profiles.with_raw_response.update_resource_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceProfileErrorBody
```

**Async**

```python
result = await async_client.resource_profiles.with_raw_response.update_resource_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |
| <code>body</code> | <code>[ResourceProfilesRequest](amazon_macie/models/resource_profiles_request.py) \| [ResourceProfilesRequestDict](amazon_macie/models/resource_profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateResourceProfileErrorBody](amazon_macie/errors/update_resource_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateResourceProfileErrorBody](amazon_macie/errors/update_resource_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_resource_profile_detections(resource_arn: str, *, body: ResourceProfilesDetectionsRequest | ResourceProfilesDetectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateResourceProfileDetectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the sensitivity scoring settings for an S3 bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_profiles.with_raw_response.update_resource_profile_detections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceProfileDetectionsErrorBody
```

**Async**

```python
result = await async_client.resource_profiles.with_raw_response.update_resource_profile_detections(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceProfileDetectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the S3 bucket that the request applies to. |
| <code>body</code> | <code>[ResourceProfilesDetectionsRequest](amazon_macie/models/resource_profiles_detections_request.py) \| [ResourceProfilesDetectionsRequestDict](amazon_macie/models/resource_profiles_detections_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateResourceProfileDetectionsErrorBody](amazon_macie/errors/update_resource_profile_detections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateResourceProfileDetectionsErrorBody](amazon_macie/errors/update_resource_profile_detections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RevealConfigurationApi

> Source: [RevealConfigurationApi](amazon_macie/apis/reveal_configuration_api.py)

<details>
<summary><code>def get_reveal_configuration(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRevealConfigurationResponse, GetRevealConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status and configuration settings for retrieving occurrences of sensitive data reported by findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reveal_configuration_api.with_raw_response.get_reveal_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRevealConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRevealConfigurationErrorBody
```

**Async**

```python
result = await async_client.reveal_configuration_api.with_raw_response.get_reveal_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRevealConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRevealConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetRevealConfigurationResponse](amazon_macie/models/get_reveal_configuration_response.py), [GetRevealConfigurationErrorBody](amazon_macie/errors/get_reveal_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRevealConfigurationResponse](amazon_macie/models/get_reveal_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRevealConfigurationErrorBody](amazon_macie/errors/get_reveal_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_reveal_configuration(*, body: RevealConfigurationRequest | RevealConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRevealConfigurationResponse, UpdateRevealConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status and configuration settings for retrieving occurrences of sensitive data reported by findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reveal_configuration_api.with_raw_response.update_reveal_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRevealConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRevealConfigurationErrorBody
```

**Async**

```python
result = await async_client.reveal_configuration_api.with_raw_response.update_reveal_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRevealConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRevealConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RevealConfigurationRequest](amazon_macie/models/reveal_configuration_request.py) \| [RevealConfigurationRequestDict](amazon_macie/models/reveal_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[UpdateRevealConfigurationResponse](amazon_macie/models/update_reveal_configuration_response.py), [UpdateRevealConfigurationErrorBody](amazon_macie/errors/update_reveal_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRevealConfigurationResponse](amazon_macie/models/update_reveal_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRevealConfigurationErrorBody](amazon_macie/errors/update_reveal_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_macie/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the tags (keys and values) that are associated with an Amazon Macie resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListTagsForResourceResponse](amazon_macie/models/list_tags_for_resource_response.py), [RawError](amazon_macie/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_macie/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_macie/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates one or more tags (keys and values) that are associated with an Amazon Macie resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>body</code> | <code>[TagsRequest](amazon_macie/models/tags_request.py) \| [TagsRequestDict](amazon_macie/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](amazon_macie/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_macie/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags (keys and values) from an Amazon Macie resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | One or more tags (keys) to remove from the resource. In an HTTP request to remove multiple tags, append the tagKeys parameter and argument for each tag to remove, separated by an ampersand (&amp;). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](amazon_macie/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_macie/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Templates

> Source: [Templates](amazon_macie/apis/templates.py)

<details>
<summary><code>def get_sensitivity_inspection_template(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSensitivityInspectionTemplateResponse, GetSensitivityInspectionTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the settings for the sensitivity inspection template for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.get_sensitivity_inspection_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSensitivityInspectionTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSensitivityInspectionTemplateErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.get_sensitivity_inspection_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSensitivityInspectionTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSensitivityInspectionTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetSensitivityInspectionTemplateResponse](amazon_macie/models/get_sensitivity_inspection_template_response.py), [GetSensitivityInspectionTemplateErrorBody](amazon_macie/errors/get_sensitivity_inspection_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSensitivityInspectionTemplateResponse](amazon_macie/models/get_sensitivity_inspection_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSensitivityInspectionTemplateErrorBody](amazon_macie/errors/get_sensitivity_inspection_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sensitivity_inspection_templates(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSensitivityInspectionTemplatesResponse, ListSensitivityInspectionTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a subset of information about the sensitivity inspection template for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.list_sensitivity_inspection_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSensitivityInspectionTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSensitivityInspectionTemplatesErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.list_sensitivity_inspection_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSensitivityInspectionTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSensitivityInspectionTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of items to include in each page of a paginated response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken string that specifies which page of results to return in a paginated response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[ListSensitivityInspectionTemplatesResponse](amazon_macie/models/list_sensitivity_inspection_templates_response.py), [ListSensitivityInspectionTemplatesErrorBody](amazon_macie/errors/list_sensitivity_inspection_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSensitivityInspectionTemplatesResponse](amazon_macie/models/list_sensitivity_inspection_templates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSensitivityInspectionTemplatesErrorBody](amazon_macie/errors/list_sensitivity_inspection_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_sensitivity_inspection_template(id_: str, *, body: TemplatesSensitivityInspectionsRequest | TemplatesSensitivityInspectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateSensitivityInspectionTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the settings for the sensitivity inspection template for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.update_sensitivity_inspection_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSensitivityInspectionTemplateErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.update_sensitivity_inspection_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSensitivityInspectionTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the Amazon Macie resource that the request applies to. |
| <code>body</code> | <code>[TemplatesSensitivityInspectionsRequest](amazon_macie/models/templates_sensitivity_inspections_request.py) \| [TemplatesSensitivityInspectionsRequestDict](amazon_macie/models/templates_sensitivity_inspections_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateSensitivityInspectionTemplateErrorBody](amazon_macie/errors/update_sensitivity_inspection_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSensitivityInspectionTemplateErrorBody](amazon_macie/errors/update_sensitivity_inspection_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Usage

> Source: [Usage](amazon_macie/apis/usage.py)

<details>
<summary><code>def get_usage_statistics(*, body: UsageStatisticsRequest | UsageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetUsageStatisticsResponse, GetUsageStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves (queries) quotas and aggregated usage data for one or more accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.usage.with_raw_response.get_usage_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUsageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageStatisticsErrorBody
```

**Async**

```python
result = await async_client.usage.with_raw_response.get_usage_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUsageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UsageStatisticsRequest](amazon_macie/models/usage_statistics_request.py) \| [UsageStatisticsRequestDict](amazon_macie/models/usage_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetUsageStatisticsResponse](amazon_macie/models/get_usage_statistics_response.py), [GetUsageStatisticsErrorBody](amazon_macie/errors/get_usage_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetUsageStatisticsResponse](amazon_macie/models/get_usage_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUsageStatisticsErrorBody](amazon_macie/errors/get_usage_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_usage_totals(*, time_range: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetUsageTotalsResponse, GetUsageTotalsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves (queries) aggregated usage data for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.usage.with_raw_response.get_usage_totals()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUsageTotalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageTotalsErrorBody
```

**Async**

```python
result = await async_client.usage.with_raw_response.get_usage_totals()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUsageTotalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageTotalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>time_range</code> | <code>str \| None</code> | The inclusive time period to retrieve the data for. Valid values are: MONTH_TO_DATE, for the current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days. If you don't specify a value for this parameter, Amazon Macie provides aggregated usage data for the preceding 30 days.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_macie/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_macie/core/results.py)&#91;[GetUsageTotalsResponse](amazon_macie/models/get_usage_totals_response.py), [GetUsageTotalsErrorBody](amazon_macie/errors/get_usage_totals_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetUsageTotalsResponse](amazon_macie/models/get_usage_totals_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUsageTotalsErrorBody](amazon_macie/errors/get_usage_totals_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_macie/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_macie/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_macie/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_macie/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_macie/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_macie/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_macie/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_macie/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

