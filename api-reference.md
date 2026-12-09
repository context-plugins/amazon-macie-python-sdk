# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonMacieClient](amazon_macie/client.py)

## Admin

> Source: [Admin](amazon_macie/apis/admin.py)

<details>
<summary><code>def describe_organization_configuration(*, request_options: RequestOptionsOrDict | None = None) -> DescribeOrganizationConfigurationResponse</code></summary>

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
try:
    response = client.admin.describe_organization_configuration()
    # TODO: Handle 'response' of type DescribeOrganizationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOrganizationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.admin.describe_organization_configuration()
    # TODO: Handle 'response' of type DescribeOrganizationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOrganizationConfigurationErrorBody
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

**OnSuccess**: <code>[DescribeOrganizationConfigurationResponse](amazon_macie/models/describe_organization_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DescribeOrganizationConfigurationErrorBody](amazon_macie/errors/describe_organization_configuration_error.py)&#93;</code>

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
<summary><code>def disable_organization_admin_account(admin_account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.admin.disable_organization_admin_account("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableOrganizationAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.admin.disable_organization_admin_account("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableOrganizationAdminAccountErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DisableOrganizationAdminAccountErrorBody](amazon_macie/errors/disable_organization_admin_account_error.py)&#93;</code>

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
<summary><code>def enable_organization_admin_account(*, body: AdminRequest | AdminRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.admin.enable_organization_admin_account()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableOrganizationAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.admin.enable_organization_admin_account()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableOrganizationAdminAccountErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[EnableOrganizationAdminAccountErrorBody](amazon_macie/errors/enable_organization_admin_account_error.py)&#93;</code>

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
<summary><code>def list_organization_admin_accounts(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListOrganizationAdminAccountsResponse</code></summary>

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
try:
    response = client.admin.list_organization_admin_accounts()
    # TODO: Handle 'response' of type ListOrganizationAdminAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOrganizationAdminAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.admin.list_organization_admin_accounts()
    # TODO: Handle 'response' of type ListOrganizationAdminAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOrganizationAdminAccountsErrorBody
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

**OnSuccess**: <code>[ListOrganizationAdminAccountsResponse](amazon_macie/models/list_organization_admin_accounts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListOrganizationAdminAccountsErrorBody](amazon_macie/errors/list_organization_admin_accounts_error.py)&#93;</code>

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
<summary><code>def update_organization_configuration(*, body: AdminConfigurationRequest | AdminConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.admin.update_organization_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateOrganizationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.admin.update_organization_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateOrganizationConfigurationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateOrganizationConfigurationErrorBody](amazon_macie/errors/update_organization_configuration_error.py)&#93;</code>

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
<summary><code>def disassociate_from_administrator_account(*, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.administrator.disassociate_from_administrator_account()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateFromAdministratorAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.administrator.disassociate_from_administrator_account()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateFromAdministratorAccountErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DisassociateFromAdministratorAccountErrorBody](amazon_macie/errors/disassociate_from_administrator_account_error.py)&#93;</code>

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
<summary><code>def get_administrator_account(*, request_options: RequestOptionsOrDict | None = None) -> GetAdministratorAccountResponse</code></summary>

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
try:
    response = client.administrator.get_administrator_account()
    # TODO: Handle 'response' of type GetAdministratorAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAdministratorAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.administrator.get_administrator_account()
    # TODO: Handle 'response' of type GetAdministratorAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAdministratorAccountErrorBody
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

**OnSuccess**: <code>[GetAdministratorAccountResponse](amazon_macie/models/get_administrator_account_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetAdministratorAccountErrorBody](amazon_macie/errors/get_administrator_account_error.py)&#93;</code>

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
<summary><code>def create_allow_list(*, body: AllowListsRequest | AllowListsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateAllowListResponse</code></summary>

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
try:
    response = client.allow_lists.create_allow_list()
    # TODO: Handle 'response' of type CreateAllowListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAllowListErrorBody
```

**Async**

```python
try:
    response = await async_client.allow_lists.create_allow_list()
    # TODO: Handle 'response' of type CreateAllowListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAllowListErrorBody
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

**OnSuccess**: <code>[CreateAllowListResponse](amazon_macie/models/create_allow_list_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[CreateAllowListErrorBody](amazon_macie/errors/create_allow_list_error.py)&#93;</code>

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
<summary><code>def delete_allow_list(id_: str, *, ignore_job_checks: str | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.allow_lists.delete_allow_list("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAllowListErrorBody
```

**Async**

```python
try:
    response = await async_client.allow_lists.delete_allow_list("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAllowListErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DeleteAllowListErrorBody](amazon_macie/errors/delete_allow_list_error.py)&#93;</code>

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
<summary><code>def get_allow_list(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAllowListResponse</code></summary>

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
try:
    response = client.allow_lists.get_allow_list("some example string")
    # TODO: Handle 'response' of type GetAllowListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAllowListErrorBody
```

**Async**

```python
try:
    response = await async_client.allow_lists.get_allow_list("some example string")
    # TODO: Handle 'response' of type GetAllowListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAllowListErrorBody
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

**OnSuccess**: <code>[GetAllowListResponse](amazon_macie/models/get_allow_list_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetAllowListErrorBody](amazon_macie/errors/get_allow_list_error.py)&#93;</code>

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
<summary><code>def list_allow_lists(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAllowListsResponse</code></summary>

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
try:
    response = client.allow_lists.list_allow_lists()
    # TODO: Handle 'response' of type ListAllowListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllowListsErrorBody
```

**Async**

```python
try:
    response = await async_client.allow_lists.list_allow_lists()
    # TODO: Handle 'response' of type ListAllowListsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAllowListsErrorBody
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

**OnSuccess**: <code>[ListAllowListsResponse](amazon_macie/models/list_allow_lists_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListAllowListsErrorBody](amazon_macie/errors/list_allow_lists_error.py)&#93;</code>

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
<summary><code>def update_allow_list(id_: str, *, body: AllowListsRequestUpdateAllowList | AllowListsRequestUpdateAllowListDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAllowListResponse</code></summary>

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
try:
    response = client.allow_lists.update_allow_list("some example string")
    # TODO: Handle 'response' of type UpdateAllowListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAllowListErrorBody
```

**Async**

```python
try:
    response = await async_client.allow_lists.update_allow_list("some example string")
    # TODO: Handle 'response' of type UpdateAllowListResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAllowListErrorBody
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

**OnSuccess**: <code>[UpdateAllowListResponse](amazon_macie/models/update_allow_list_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateAllowListErrorBody](amazon_macie/errors/update_allow_list_error.py)&#93;</code>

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
<summary><code>def batch_update_automated_discovery_accounts(*, body: AutomatedDiscoveryAccountsRequest | AutomatedDiscoveryAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchUpdateAutomatedDiscoveryAccountsResponse</code></summary>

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
try:
    response = client.automated_discovery.batch_update_automated_discovery_accounts()
    # TODO: Handle 'response' of type BatchUpdateAutomatedDiscoveryAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateAutomatedDiscoveryAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.automated_discovery.batch_update_automated_discovery_accounts()
    # TODO: Handle 'response' of type BatchUpdateAutomatedDiscoveryAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateAutomatedDiscoveryAccountsErrorBody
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

**OnSuccess**: <code>[BatchUpdateAutomatedDiscoveryAccountsResponse](amazon_macie/models/batch_update_automated_discovery_accounts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[BatchUpdateAutomatedDiscoveryAccountsErrorBody](amazon_macie/errors/batch_update_automated_discovery_accounts_error.py)&#93;</code>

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
<summary><code>def get_automated_discovery_configuration(*, request_options: RequestOptionsOrDict | None = None) -> GetAutomatedDiscoveryConfigurationResponse</code></summary>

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
try:
    response = client.automated_discovery.get_automated_discovery_configuration()
    # TODO: Handle 'response' of type GetAutomatedDiscoveryConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAutomatedDiscoveryConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.automated_discovery.get_automated_discovery_configuration()
    # TODO: Handle 'response' of type GetAutomatedDiscoveryConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAutomatedDiscoveryConfigurationErrorBody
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

**OnSuccess**: <code>[GetAutomatedDiscoveryConfigurationResponse](amazon_macie/models/get_automated_discovery_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetAutomatedDiscoveryConfigurationErrorBody](amazon_macie/errors/get_automated_discovery_configuration_error.py)&#93;</code>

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
<summary><code>def list_automated_discovery_accounts(*, account_ids: list[str] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAutomatedDiscoveryAccountsResponse</code></summary>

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
try:
    response = client.automated_discovery.list_automated_discovery_accounts()
    # TODO: Handle 'response' of type ListAutomatedDiscoveryAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAutomatedDiscoveryAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.automated_discovery.list_automated_discovery_accounts()
    # TODO: Handle 'response' of type ListAutomatedDiscoveryAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAutomatedDiscoveryAccountsErrorBody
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

**OnSuccess**: <code>[ListAutomatedDiscoveryAccountsResponse](amazon_macie/models/list_automated_discovery_accounts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListAutomatedDiscoveryAccountsErrorBody](amazon_macie/errors/list_automated_discovery_accounts_error.py)&#93;</code>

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
<summary><code>def update_automated_discovery_configuration(*, body: AutomatedDiscoveryConfigurationRequest | AutomatedDiscoveryConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.automated_discovery.update_automated_discovery_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAutomatedDiscoveryConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.automated_discovery.update_automated_discovery_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAutomatedDiscoveryConfigurationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateAutomatedDiscoveryConfigurationErrorBody](amazon_macie/errors/update_automated_discovery_configuration_error.py)&#93;</code>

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
<summary><code>def get_classification_export_configuration(*, request_options: RequestOptionsOrDict | None = None) -> GetClassificationExportConfigurationResponse</code></summary>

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
try:
    response = client.classification_export_configuration_api.get_classification_export_configuration()
    # TODO: Handle 'response' of type GetClassificationExportConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClassificationExportConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.classification_export_configuration_api.get_classification_export_configuration()
    # TODO: Handle 'response' of type GetClassificationExportConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClassificationExportConfigurationErrorBody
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

**OnSuccess**: <code>[GetClassificationExportConfigurationResponse](amazon_macie/models/get_classification_export_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetClassificationExportConfigurationErrorBody](amazon_macie/errors/get_classification_export_configuration_error.py)&#93;</code>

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
<summary><code>def put_classification_export_configuration(*, body: ClassificationExportConfigurationRequest | ClassificationExportConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutClassificationExportConfigurationResponse</code></summary>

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
try:
    response = client.classification_export_configuration_api.put_classification_export_configuration()
    # TODO: Handle 'response' of type PutClassificationExportConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutClassificationExportConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.classification_export_configuration_api.put_classification_export_configuration()
    # TODO: Handle 'response' of type PutClassificationExportConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutClassificationExportConfigurationErrorBody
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

**OnSuccess**: <code>[PutClassificationExportConfigurationResponse](amazon_macie/models/put_classification_export_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[PutClassificationExportConfigurationErrorBody](amazon_macie/errors/put_classification_export_configuration_error.py)&#93;</code>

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
<summary><code>def get_classification_scope(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetClassificationScopeResponse</code></summary>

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
try:
    response = client.classification_scopes.get_classification_scope("some example string")
    # TODO: Handle 'response' of type GetClassificationScopeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClassificationScopeErrorBody
```

**Async**

```python
try:
    response = await async_client.classification_scopes.get_classification_scope("some example string")
    # TODO: Handle 'response' of type GetClassificationScopeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClassificationScopeErrorBody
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

**OnSuccess**: <code>[GetClassificationScopeResponse](amazon_macie/models/get_classification_scope_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetClassificationScopeErrorBody](amazon_macie/errors/get_classification_scope_error.py)&#93;</code>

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
<summary><code>def list_classification_scopes(*, name: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListClassificationScopesResponse</code></summary>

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
try:
    response = client.classification_scopes.list_classification_scopes()
    # TODO: Handle 'response' of type ListClassificationScopesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClassificationScopesErrorBody
```

**Async**

```python
try:
    response = await async_client.classification_scopes.list_classification_scopes()
    # TODO: Handle 'response' of type ListClassificationScopesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClassificationScopesErrorBody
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

**OnSuccess**: <code>[ListClassificationScopesResponse](amazon_macie/models/list_classification_scopes_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListClassificationScopesErrorBody](amazon_macie/errors/list_classification_scopes_error.py)&#93;</code>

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
<summary><code>def update_classification_scope(id_: str, *, body: ClassificationScopesRequest | ClassificationScopesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.classification_scopes.update_classification_scope("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClassificationScopeErrorBody
```

**Async**

```python
try:
    response = await async_client.classification_scopes.update_classification_scope("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClassificationScopeErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateClassificationScopeErrorBody](amazon_macie/errors/update_classification_scope_error.py)&#93;</code>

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
<summary><code>def batch_get_custom_data_identifiers(*, body: CustomDataIdentifiersGetRequest | CustomDataIdentifiersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetCustomDataIdentifiersResponse</code></summary>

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
try:
    response = client.custom_data_identifiers_api.batch_get_custom_data_identifiers()
    # TODO: Handle 'response' of type BatchGetCustomDataIdentifiersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCustomDataIdentifiersErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_data_identifiers_api.batch_get_custom_data_identifiers()
    # TODO: Handle 'response' of type BatchGetCustomDataIdentifiersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCustomDataIdentifiersErrorBody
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

**OnSuccess**: <code>[BatchGetCustomDataIdentifiersResponse](amazon_macie/models/batch_get_custom_data_identifiers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[BatchGetCustomDataIdentifiersErrorBody](amazon_macie/errors/batch_get_custom_data_identifiers_error.py)&#93;</code>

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
<summary><code>def create_custom_data_identifier(*, body: CustomDataIdentifiersRequest | CustomDataIdentifiersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateCustomDataIdentifierResponse</code></summary>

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
try:
    response = client.custom_data_identifiers_api.create_custom_data_identifier()
    # TODO: Handle 'response' of type CreateCustomDataIdentifierResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomDataIdentifierErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_data_identifiers_api.create_custom_data_identifier()
    # TODO: Handle 'response' of type CreateCustomDataIdentifierResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomDataIdentifierErrorBody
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

**OnSuccess**: <code>[CreateCustomDataIdentifierResponse](amazon_macie/models/create_custom_data_identifier_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[CreateCustomDataIdentifierErrorBody](amazon_macie/errors/create_custom_data_identifier_error.py)&#93;</code>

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
<summary><code>def delete_custom_data_identifier(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.custom_data_identifiers_api.delete_custom_data_identifier("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomDataIdentifierErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_data_identifiers_api.delete_custom_data_identifier("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomDataIdentifierErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DeleteCustomDataIdentifierErrorBody](amazon_macie/errors/delete_custom_data_identifier_error.py)&#93;</code>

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
<summary><code>def get_custom_data_identifier(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetCustomDataIdentifierResponse</code></summary>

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
try:
    response = client.custom_data_identifiers_api.get_custom_data_identifier("some example string")
    # TODO: Handle 'response' of type GetCustomDataIdentifierResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomDataIdentifierErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_data_identifiers_api.get_custom_data_identifier("some example string")
    # TODO: Handle 'response' of type GetCustomDataIdentifierResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomDataIdentifierErrorBody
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

**OnSuccess**: <code>[GetCustomDataIdentifierResponse](amazon_macie/models/get_custom_data_identifier_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetCustomDataIdentifierErrorBody](amazon_macie/errors/get_custom_data_identifier_error.py)&#93;</code>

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
<summary><code>def list_custom_data_identifiers(*, body: CustomDataIdentifiersListRequest | CustomDataIdentifiersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCustomDataIdentifiersResponse</code></summary>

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
try:
    response = client.custom_data_identifiers_api.list_custom_data_identifiers()
    # TODO: Handle 'response' of type ListCustomDataIdentifiersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCustomDataIdentifiersErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_data_identifiers_api.list_custom_data_identifiers()
    # TODO: Handle 'response' of type ListCustomDataIdentifiersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCustomDataIdentifiersErrorBody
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

**OnSuccess**: <code>[ListCustomDataIdentifiersResponse](amazon_macie/models/list_custom_data_identifiers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListCustomDataIdentifiersErrorBody](amazon_macie/errors/list_custom_data_identifiers_error.py)&#93;</code>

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
<summary><code>def test_custom_data_identifier(*, body: CustomDataIdentifiersTestRequest | CustomDataIdentifiersTestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TestCustomDataIdentifierResponse</code></summary>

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
try:
    response = client.custom_data_identifiers_api.test_custom_data_identifier()
    # TODO: Handle 'response' of type TestCustomDataIdentifierResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestCustomDataIdentifierErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_data_identifiers_api.test_custom_data_identifier()
    # TODO: Handle 'response' of type TestCustomDataIdentifierResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestCustomDataIdentifierErrorBody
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

**OnSuccess**: <code>[TestCustomDataIdentifierResponse](amazon_macie/models/test_custom_data_identifier_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[TestCustomDataIdentifierErrorBody](amazon_macie/errors/test_custom_data_identifier_error.py)&#93;</code>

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
<summary><code>def describe_buckets(*, body: DatasourcesS3Request | DatasourcesS3RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeBucketsResponse</code></summary>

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
try:
    response = client.data_sources.describe_buckets()
    # TODO: Handle 'response' of type DescribeBucketsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeBucketsErrorBody
```

**Async**

```python
try:
    response = await async_client.data_sources.describe_buckets()
    # TODO: Handle 'response' of type DescribeBucketsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeBucketsErrorBody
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

**OnSuccess**: <code>[DescribeBucketsResponse](amazon_macie/models/describe_buckets_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DescribeBucketsErrorBody](amazon_macie/errors/describe_buckets_error.py)&#93;</code>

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
<summary><code>def get_bucket_statistics(*, body: DatasourcesS3StatisticsRequest | DatasourcesS3StatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetBucketStatisticsResponse</code></summary>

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
try:
    response = client.data_sources.get_bucket_statistics()
    # TODO: Handle 'response' of type GetBucketStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketStatisticsErrorBody
```

**Async**

```python
try:
    response = await async_client.data_sources.get_bucket_statistics()
    # TODO: Handle 'response' of type GetBucketStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBucketStatisticsErrorBody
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

**OnSuccess**: <code>[GetBucketStatisticsResponse](amazon_macie/models/get_bucket_statistics_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetBucketStatisticsErrorBody](amazon_macie/errors/get_bucket_statistics_error.py)&#93;</code>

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
<summary><code>def search_resources(*, body: DatasourcesSearchResourcesRequest | DatasourcesSearchResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SearchResourcesResponse</code></summary>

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
try:
    response = client.data_sources.search_resources()
    # TODO: Handle 'response' of type SearchResourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchResourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.data_sources.search_resources()
    # TODO: Handle 'response' of type SearchResourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchResourcesErrorBody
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

**OnSuccess**: <code>[SearchResourcesResponse](amazon_macie/models/search_resources_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[SearchResourcesErrorBody](amazon_macie/errors/search_resources_error.py)&#93;</code>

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
<summary><code>def create_sample_findings(*, body: FindingsSampleRequest | FindingsSampleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.findings.create_sample_findings()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSampleFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.create_sample_findings()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSampleFindingsErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[CreateSampleFindingsErrorBody](amazon_macie/errors/create_sample_findings_error.py)&#93;</code>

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
<summary><code>def get_finding_statistics(*, body: FindingsStatisticsRequest | FindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetFindingStatisticsResponse</code></summary>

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
try:
    response = client.findings.get_finding_statistics()
    # TODO: Handle 'response' of type GetFindingStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingStatisticsErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.get_finding_statistics()
    # TODO: Handle 'response' of type GetFindingStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingStatisticsErrorBody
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

**OnSuccess**: <code>[GetFindingStatisticsResponse](amazon_macie/models/get_finding_statistics_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetFindingStatisticsErrorBody](amazon_macie/errors/get_finding_statistics_error.py)&#93;</code>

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
<summary><code>def get_findings(*, body: FindingsDescribeRequest | FindingsDescribeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetFindingsResponse</code></summary>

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
try:
    response = client.findings.get_findings()
    # TODO: Handle 'response' of type GetFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.get_findings()
    # TODO: Handle 'response' of type GetFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsErrorBody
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

**OnSuccess**: <code>[GetFindingsResponse](amazon_macie/models/get_findings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetFindingsErrorBody](amazon_macie/errors/get_findings_error.py)&#93;</code>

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
<summary><code>def get_sensitive_data_occurrences(finding_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSensitiveDataOccurrencesResponse</code></summary>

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
try:
    response = client.findings.get_sensitive_data_occurrences("some example string")
    # TODO: Handle 'response' of type GetSensitiveDataOccurrencesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSensitiveDataOccurrencesErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.get_sensitive_data_occurrences("some example string")
    # TODO: Handle 'response' of type GetSensitiveDataOccurrencesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSensitiveDataOccurrencesErrorBody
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

**OnSuccess**: <code>[GetSensitiveDataOccurrencesResponse](amazon_macie/models/get_sensitive_data_occurrences_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetSensitiveDataOccurrencesErrorBody](amazon_macie/errors/get_sensitive_data_occurrences_error.py)&#93;</code>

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
<summary><code>def get_sensitive_data_occurrences_availability(finding_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSensitiveDataOccurrencesAvailabilityResponse</code></summary>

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
try:
    response = client.findings.get_sensitive_data_occurrences_availability("some example string")
    # TODO: Handle 'response' of type GetSensitiveDataOccurrencesAvailabilityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSensitiveDataOccurrencesAvailabilityErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.get_sensitive_data_occurrences_availability("some example string")
    # TODO: Handle 'response' of type GetSensitiveDataOccurrencesAvailabilityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSensitiveDataOccurrencesAvailabilityErrorBody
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

**OnSuccess**: <code>[GetSensitiveDataOccurrencesAvailabilityResponse](amazon_macie/models/get_sensitive_data_occurrences_availability_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetSensitiveDataOccurrencesAvailabilityErrorBody](amazon_macie/errors/get_sensitive_data_occurrences_availability_error.py)&#93;</code>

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
<summary><code>def list_findings(*, body: FindingsRequest | FindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFindingsResponse</code></summary>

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
try:
    response = client.findings.list_findings()
    # TODO: Handle 'response' of type ListFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.list_findings()
    # TODO: Handle 'response' of type ListFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsErrorBody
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

**OnSuccess**: <code>[ListFindingsResponse](amazon_macie/models/list_findings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListFindingsErrorBody](amazon_macie/errors/list_findings_error.py)&#93;</code>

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
<summary><code>def get_findings_publication_configuration(*, request_options: RequestOptionsOrDict | None = None) -> GetFindingsPublicationConfigurationResponse</code></summary>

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
try:
    response = client.findings_publication_configuration.get_findings_publication_configuration()
    # TODO: Handle 'response' of type GetFindingsPublicationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsPublicationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.findings_publication_configuration.get_findings_publication_configuration()
    # TODO: Handle 'response' of type GetFindingsPublicationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsPublicationConfigurationErrorBody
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

**OnSuccess**: <code>[GetFindingsPublicationConfigurationResponse](amazon_macie/models/get_findings_publication_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetFindingsPublicationConfigurationErrorBody](amazon_macie/errors/get_findings_publication_configuration_error.py)&#93;</code>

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
<summary><code>def put_findings_publication_configuration(*, body: FindingsPublicationConfigurationRequest | FindingsPublicationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.findings_publication_configuration.put_findings_publication_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutFindingsPublicationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.findings_publication_configuration.put_findings_publication_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutFindingsPublicationConfigurationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[PutFindingsPublicationConfigurationErrorBody](amazon_macie/errors/put_findings_publication_configuration_error.py)&#93;</code>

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
<summary><code>def create_findings_filter(*, body: FindingsfiltersRequest | FindingsfiltersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateFindingsFilterResponse</code></summary>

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
try:
    response = client.findingsfilters.create_findings_filter()
    # TODO: Handle 'response' of type CreateFindingsFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFindingsFilterErrorBody
```

**Async**

```python
try:
    response = await async_client.findingsfilters.create_findings_filter()
    # TODO: Handle 'response' of type CreateFindingsFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFindingsFilterErrorBody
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

**OnSuccess**: <code>[CreateFindingsFilterResponse](amazon_macie/models/create_findings_filter_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[CreateFindingsFilterErrorBody](amazon_macie/errors/create_findings_filter_error.py)&#93;</code>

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
<summary><code>def delete_findings_filter(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.findingsfilters.delete_findings_filter("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFindingsFilterErrorBody
```

**Async**

```python
try:
    response = await async_client.findingsfilters.delete_findings_filter("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFindingsFilterErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DeleteFindingsFilterErrorBody](amazon_macie/errors/delete_findings_filter_error.py)&#93;</code>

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
<summary><code>def get_findings_filter(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetFindingsFilterResponse</code></summary>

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
try:
    response = client.findingsfilters.get_findings_filter("some example string")
    # TODO: Handle 'response' of type GetFindingsFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsFilterErrorBody
```

**Async**

```python
try:
    response = await async_client.findingsfilters.get_findings_filter("some example string")
    # TODO: Handle 'response' of type GetFindingsFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsFilterErrorBody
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

**OnSuccess**: <code>[GetFindingsFilterResponse](amazon_macie/models/get_findings_filter_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetFindingsFilterErrorBody](amazon_macie/errors/get_findings_filter_error.py)&#93;</code>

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
<summary><code>def list_findings_filters(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFindingsFiltersResponse</code></summary>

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
try:
    response = client.findingsfilters.list_findings_filters()
    # TODO: Handle 'response' of type ListFindingsFiltersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsFiltersErrorBody
```

**Async**

```python
try:
    response = await async_client.findingsfilters.list_findings_filters()
    # TODO: Handle 'response' of type ListFindingsFiltersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsFiltersErrorBody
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

**OnSuccess**: <code>[ListFindingsFiltersResponse](amazon_macie/models/list_findings_filters_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListFindingsFiltersErrorBody](amazon_macie/errors/list_findings_filters_error.py)&#93;</code>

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
<summary><code>def update_findings_filter(id_: str, *, body: FindingsfiltersRequestUpdateFindingsFilter | FindingsfiltersRequestUpdateFindingsFilterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateFindingsFilterResponse</code></summary>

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
try:
    response = client.findingsfilters.update_findings_filter("some example string")
    # TODO: Handle 'response' of type UpdateFindingsFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFindingsFilterErrorBody
```

**Async**

```python
try:
    response = await async_client.findingsfilters.update_findings_filter("some example string")
    # TODO: Handle 'response' of type UpdateFindingsFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFindingsFilterErrorBody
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

**OnSuccess**: <code>[UpdateFindingsFilterResponse](amazon_macie/models/update_findings_filter_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateFindingsFilterErrorBody](amazon_macie/errors/update_findings_filter_error.py)&#93;</code>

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
<summary><code>def accept_invitation(*, body: InvitationsAcceptRequest | InvitationsAcceptRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.invitations.accept_invitation()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInvitationErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.accept_invitation()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInvitationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[AcceptInvitationErrorBody](amazon_macie/errors/accept_invitation_error.py)&#93;</code>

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
<summary><code>def create_invitations(*, body: InvitationsRequest | InvitationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateInvitationsResponse</code></summary>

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
try:
    response = client.invitations.create_invitations()
    # TODO: Handle 'response' of type CreateInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInvitationsErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.create_invitations()
    # TODO: Handle 'response' of type CreateInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInvitationsErrorBody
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

**OnSuccess**: <code>[CreateInvitationsResponse](amazon_macie/models/create_invitations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[CreateInvitationsErrorBody](amazon_macie/errors/create_invitations_error.py)&#93;</code>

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
<summary><code>def decline_invitations(*, body: InvitationsDeclineRequest | InvitationsDeclineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeclineInvitationsResponse</code></summary>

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
try:
    response = client.invitations.decline_invitations()
    # TODO: Handle 'response' of type DeclineInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeclineInvitationsErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.decline_invitations()
    # TODO: Handle 'response' of type DeclineInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeclineInvitationsErrorBody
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

**OnSuccess**: <code>[DeclineInvitationsResponse](amazon_macie/models/decline_invitations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DeclineInvitationsErrorBody](amazon_macie/errors/decline_invitations_error.py)&#93;</code>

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
<summary><code>def delete_invitations(*, body: InvitationsDeleteRequest | InvitationsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteInvitationsResponse</code></summary>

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
try:
    response = client.invitations.delete_invitations()
    # TODO: Handle 'response' of type DeleteInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInvitationsErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.delete_invitations()
    # TODO: Handle 'response' of type DeleteInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInvitationsErrorBody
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

**OnSuccess**: <code>[DeleteInvitationsResponse](amazon_macie/models/delete_invitations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DeleteInvitationsErrorBody](amazon_macie/errors/delete_invitations_error.py)&#93;</code>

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
<summary><code>def get_invitations_count(*, request_options: RequestOptionsOrDict | None = None) -> GetInvitationsCountResponse</code></summary>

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
try:
    response = client.invitations.get_invitations_count()
    # TODO: Handle 'response' of type GetInvitationsCountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInvitationsCountErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.get_invitations_count()
    # TODO: Handle 'response' of type GetInvitationsCountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInvitationsCountErrorBody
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

**OnSuccess**: <code>[GetInvitationsCountResponse](amazon_macie/models/get_invitations_count_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetInvitationsCountErrorBody](amazon_macie/errors/get_invitations_count_error.py)&#93;</code>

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
<summary><code>def list_invitations(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListInvitationsResponse</code></summary>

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
try:
    response = client.invitations.list_invitations()
    # TODO: Handle 'response' of type ListInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInvitationsErrorBody
```

**Async**

```python
try:
    response = await async_client.invitations.list_invitations()
    # TODO: Handle 'response' of type ListInvitationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInvitationsErrorBody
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

**OnSuccess**: <code>[ListInvitationsResponse](amazon_macie/models/list_invitations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListInvitationsErrorBody](amazon_macie/errors/list_invitations_error.py)&#93;</code>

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
<summary><code>def create_classification_job(*, body: JobsRequest | JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateClassificationJobResponse</code></summary>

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
try:
    response = client.jobs.create_classification_job()
    # TODO: Handle 'response' of type CreateClassificationJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClassificationJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.create_classification_job()
    # TODO: Handle 'response' of type CreateClassificationJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClassificationJobErrorBody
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

**OnSuccess**: <code>[CreateClassificationJobResponse](amazon_macie/models/create_classification_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[CreateClassificationJobErrorBody](amazon_macie/errors/create_classification_job_error.py)&#93;</code>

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
<summary><code>def describe_classification_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeClassificationJobResponse</code></summary>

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
try:
    response = client.jobs.describe_classification_job("some example string")
    # TODO: Handle 'response' of type DescribeClassificationJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeClassificationJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.describe_classification_job("some example string")
    # TODO: Handle 'response' of type DescribeClassificationJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeClassificationJobErrorBody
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

**OnSuccess**: <code>[DescribeClassificationJobResponse](amazon_macie/models/describe_classification_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DescribeClassificationJobErrorBody](amazon_macie/errors/describe_classification_job_error.py)&#93;</code>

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
<summary><code>def list_classification_jobs(*, body: JobsListRequest | JobsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListClassificationJobsResponse</code></summary>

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
try:
    response = client.jobs.list_classification_jobs()
    # TODO: Handle 'response' of type ListClassificationJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClassificationJobsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.list_classification_jobs()
    # TODO: Handle 'response' of type ListClassificationJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClassificationJobsErrorBody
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

**OnSuccess**: <code>[ListClassificationJobsResponse](amazon_macie/models/list_classification_jobs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListClassificationJobsErrorBody](amazon_macie/errors/list_classification_jobs_error.py)&#93;</code>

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
<summary><code>def update_classification_job(job_id: str, *, body: JobsRequestUpdateClassificationJob | JobsRequestUpdateClassificationJobDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.jobs.update_classification_job("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClassificationJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.update_classification_job("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClassificationJobErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateClassificationJobErrorBody](amazon_macie/errors/update_classification_job_error.py)&#93;</code>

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
<summary><code>def disable_macie(*, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.macie.disable_macie()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableMacieErrorBody
```

**Async**

```python
try:
    response = await async_client.macie.disable_macie()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableMacieErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DisableMacieErrorBody](amazon_macie/errors/disable_macie_error.py)&#93;</code>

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
<summary><code>def enable_macie(*, body: MacieRequest | MacieRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.macie.enable_macie()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableMacieErrorBody
```

**Async**

```python
try:
    response = await async_client.macie.enable_macie()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableMacieErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[EnableMacieErrorBody](amazon_macie/errors/enable_macie_error.py)&#93;</code>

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
<summary><code>def get_macie_session(*, request_options: RequestOptionsOrDict | None = None) -> GetMacieSessionResponse</code></summary>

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
try:
    response = client.macie.get_macie_session()
    # TODO: Handle 'response' of type GetMacieSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMacieSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.macie.get_macie_session()
    # TODO: Handle 'response' of type GetMacieSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMacieSessionErrorBody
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

**OnSuccess**: <code>[GetMacieSessionResponse](amazon_macie/models/get_macie_session_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetMacieSessionErrorBody](amazon_macie/errors/get_macie_session_error.py)&#93;</code>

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
<summary><code>def update_macie_session(*, body: MacieRequestUpdateMacieSession | MacieRequestUpdateMacieSessionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.macie.update_macie_session()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMacieSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.macie.update_macie_session()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMacieSessionErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateMacieSessionErrorBody](amazon_macie/errors/update_macie_session_error.py)&#93;</code>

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
<summary><code>def update_member_session(id_: str, *, body: MacieMembersRequest | MacieMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.macie.update_member_session("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMemberSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.macie.update_member_session("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMemberSessionErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateMemberSessionErrorBody](amazon_macie/errors/update_member_session_error.py)&#93;</code>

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
<summary><code>def list_managed_data_identifiers(*, body: ManagedDataIdentifiersListRequest | ManagedDataIdentifiersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListManagedDataIdentifiersResponse</code></summary>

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
try:
    response = client.managed_data_identifiers.list_managed_data_identifiers()
    # TODO: Handle 'response' of type ListManagedDataIdentifiersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.managed_data_identifiers.list_managed_data_identifiers()
    # TODO: Handle 'response' of type ListManagedDataIdentifiersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[ListManagedDataIdentifiersResponse](amazon_macie/models/list_managed_data_identifiers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[RawError](amazon_macie/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Master

> Source: [Master](amazon_macie/apis/master.py)

<details>
<summary><code>def disassociate_from_master_account(*, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.master.disassociate_from_master_account()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateFromMasterAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.master.disassociate_from_master_account()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateFromMasterAccountErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DisassociateFromMasterAccountErrorBody](amazon_macie/errors/disassociate_from_master_account_error.py)&#93;</code>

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
<summary><code>def get_master_account(*, request_options: RequestOptionsOrDict | None = None) -> GetMasterAccountResponse</code></summary>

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
try:
    response = client.master.get_master_account()
    # TODO: Handle 'response' of type GetMasterAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMasterAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.master.get_master_account()
    # TODO: Handle 'response' of type GetMasterAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMasterAccountErrorBody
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

**OnSuccess**: <code>[GetMasterAccountResponse](amazon_macie/models/get_master_account_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetMasterAccountErrorBody](amazon_macie/errors/get_master_account_error.py)&#93;</code>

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
<summary><code>def create_member(*, body: MembersRequest | MembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateMemberResponse</code></summary>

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
try:
    response = client.members.create_member()
    # TODO: Handle 'response' of type CreateMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.members.create_member()
    # TODO: Handle 'response' of type CreateMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMemberErrorBody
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

**OnSuccess**: <code>[CreateMemberResponse](amazon_macie/models/create_member_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[CreateMemberErrorBody](amazon_macie/errors/create_member_error.py)&#93;</code>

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
<summary><code>def delete_member(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.members.delete_member("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.members.delete_member("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMemberErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DeleteMemberErrorBody](amazon_macie/errors/delete_member_error.py)&#93;</code>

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
<summary><code>def disassociate_member(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.members.disassociate_member("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.members.disassociate_member("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[DisassociateMemberErrorBody](amazon_macie/errors/disassociate_member_error.py)&#93;</code>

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
<summary><code>def get_member(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMemberResponse</code></summary>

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
try:
    response = client.members.get_member("some example string")
    # TODO: Handle 'response' of type GetMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.members.get_member("some example string")
    # TODO: Handle 'response' of type GetMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMemberErrorBody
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

**OnSuccess**: <code>[GetMemberResponse](amazon_macie/models/get_member_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetMemberErrorBody](amazon_macie/errors/get_member_error.py)&#93;</code>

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
<summary><code>def list_members(*, max_results: int | None = None, next_token: str | None = None, only_associated: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMembersResponse</code></summary>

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
try:
    response = client.members.list_members()
    # TODO: Handle 'response' of type ListMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.members.list_members()
    # TODO: Handle 'response' of type ListMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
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

**OnSuccess**: <code>[ListMembersResponse](amazon_macie/models/list_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListMembersErrorBody](amazon_macie/errors/list_members_error.py)&#93;</code>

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
<summary><code>def get_resource_profile(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetResourceProfileResponse</code></summary>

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
try:
    response = client.resource_profiles.get_resource_profile("some example string")
    # TODO: Handle 'response' of type GetResourceProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_profiles.get_resource_profile("some example string")
    # TODO: Handle 'response' of type GetResourceProfileResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceProfileErrorBody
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

**OnSuccess**: <code>[GetResourceProfileResponse](amazon_macie/models/get_resource_profile_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetResourceProfileErrorBody](amazon_macie/errors/get_resource_profile_error.py)&#93;</code>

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
<summary><code>def list_resource_profile_artifacts(resource_arn: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListResourceProfileArtifactsResponse</code></summary>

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
try:
    response = client.resource_profiles.list_resource_profile_artifacts("some example string")
    # TODO: Handle 'response' of type ListResourceProfileArtifactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListResourceProfileArtifactsErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_profiles.list_resource_profile_artifacts("some example string")
    # TODO: Handle 'response' of type ListResourceProfileArtifactsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListResourceProfileArtifactsErrorBody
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

**OnSuccess**: <code>[ListResourceProfileArtifactsResponse](amazon_macie/models/list_resource_profile_artifacts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListResourceProfileArtifactsErrorBody](amazon_macie/errors/list_resource_profile_artifacts_error.py)&#93;</code>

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
<summary><code>def list_resource_profile_detections(resource_arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListResourceProfileDetectionsResponse</code></summary>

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
try:
    response = client.resource_profiles.list_resource_profile_detections("some example string")
    # TODO: Handle 'response' of type ListResourceProfileDetectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListResourceProfileDetectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_profiles.list_resource_profile_detections("some example string")
    # TODO: Handle 'response' of type ListResourceProfileDetectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListResourceProfileDetectionsErrorBody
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

**OnSuccess**: <code>[ListResourceProfileDetectionsResponse](amazon_macie/models/list_resource_profile_detections_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListResourceProfileDetectionsErrorBody](amazon_macie/errors/list_resource_profile_detections_error.py)&#93;</code>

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
<summary><code>def update_resource_profile(resource_arn: str, *, body: ResourceProfilesRequest | ResourceProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.resource_profiles.update_resource_profile("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateResourceProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_profiles.update_resource_profile("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateResourceProfileErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateResourceProfileErrorBody](amazon_macie/errors/update_resource_profile_error.py)&#93;</code>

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
<summary><code>def update_resource_profile_detections(resource_arn: str, *, body: ResourceProfilesDetectionsRequest | ResourceProfilesDetectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.resource_profiles.update_resource_profile_detections("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateResourceProfileDetectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.resource_profiles.update_resource_profile_detections("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateResourceProfileDetectionsErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateResourceProfileDetectionsErrorBody](amazon_macie/errors/update_resource_profile_detections_error.py)&#93;</code>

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
<summary><code>def get_reveal_configuration(*, request_options: RequestOptionsOrDict | None = None) -> GetRevealConfigurationResponse</code></summary>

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
try:
    response = client.reveal_configuration_api.get_reveal_configuration()
    # TODO: Handle 'response' of type GetRevealConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRevealConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.reveal_configuration_api.get_reveal_configuration()
    # TODO: Handle 'response' of type GetRevealConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRevealConfigurationErrorBody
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

**OnSuccess**: <code>[GetRevealConfigurationResponse](amazon_macie/models/get_reveal_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetRevealConfigurationErrorBody](amazon_macie/errors/get_reveal_configuration_error.py)&#93;</code>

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
<summary><code>def update_reveal_configuration(*, body: RevealConfigurationRequest | RevealConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateRevealConfigurationResponse</code></summary>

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
try:
    response = client.reveal_configuration_api.update_reveal_configuration()
    # TODO: Handle 'response' of type UpdateRevealConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRevealConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.reveal_configuration_api.update_reveal_configuration()
    # TODO: Handle 'response' of type UpdateRevealConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRevealConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateRevealConfigurationResponse](amazon_macie/models/update_reveal_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateRevealConfigurationErrorBody](amazon_macie/errors/update_reveal_configuration_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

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
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_macie/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[RawError](amazon_macie/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[RawError](amazon_macie/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[RawError](amazon_macie/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Templates

> Source: [Templates](amazon_macie/apis/templates.py)

<details>
<summary><code>def get_sensitivity_inspection_template(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSensitivityInspectionTemplateResponse</code></summary>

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
try:
    response = client.templates.get_sensitivity_inspection_template("some example string")
    # TODO: Handle 'response' of type GetSensitivityInspectionTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSensitivityInspectionTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.get_sensitivity_inspection_template("some example string")
    # TODO: Handle 'response' of type GetSensitivityInspectionTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSensitivityInspectionTemplateErrorBody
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

**OnSuccess**: <code>[GetSensitivityInspectionTemplateResponse](amazon_macie/models/get_sensitivity_inspection_template_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetSensitivityInspectionTemplateErrorBody](amazon_macie/errors/get_sensitivity_inspection_template_error.py)&#93;</code>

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
<summary><code>def list_sensitivity_inspection_templates(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSensitivityInspectionTemplatesResponse</code></summary>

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
try:
    response = client.templates.list_sensitivity_inspection_templates()
    # TODO: Handle 'response' of type ListSensitivityInspectionTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSensitivityInspectionTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.list_sensitivity_inspection_templates()
    # TODO: Handle 'response' of type ListSensitivityInspectionTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSensitivityInspectionTemplatesErrorBody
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

**OnSuccess**: <code>[ListSensitivityInspectionTemplatesResponse](amazon_macie/models/list_sensitivity_inspection_templates_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[ListSensitivityInspectionTemplatesErrorBody](amazon_macie/errors/list_sensitivity_inspection_templates_error.py)&#93;</code>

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
<summary><code>def update_sensitivity_inspection_template(id_: str, *, body: TemplatesSensitivityInspectionsRequest | TemplatesSensitivityInspectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.templates.update_sensitivity_inspection_template("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSensitivityInspectionTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.templates.update_sensitivity_inspection_template("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSensitivityInspectionTemplateErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[UpdateSensitivityInspectionTemplateErrorBody](amazon_macie/errors/update_sensitivity_inspection_template_error.py)&#93;</code>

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
<summary><code>def get_usage_statistics(*, body: UsageStatisticsRequest | UsageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetUsageStatisticsResponse</code></summary>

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
try:
    response = client.usage.get_usage_statistics()
    # TODO: Handle 'response' of type GetUsageStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUsageStatisticsErrorBody
```

**Async**

```python
try:
    response = await async_client.usage.get_usage_statistics()
    # TODO: Handle 'response' of type GetUsageStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUsageStatisticsErrorBody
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

**OnSuccess**: <code>[GetUsageStatisticsResponse](amazon_macie/models/get_usage_statistics_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetUsageStatisticsErrorBody](amazon_macie/errors/get_usage_statistics_error.py)&#93;</code>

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
<summary><code>def get_usage_totals(*, time_range: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetUsageTotalsResponse</code></summary>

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
try:
    response = client.usage.get_usage_totals()
    # TODO: Handle 'response' of type GetUsageTotalsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUsageTotalsErrorBody
```

**Async**

```python
try:
    response = await async_client.usage.get_usage_totals()
    # TODO: Handle 'response' of type GetUsageTotalsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUsageTotalsErrorBody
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

**OnSuccess**: <code>[GetUsageTotalsResponse](amazon_macie/models/get_usage_totals_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_macie/core/exceptions.py)&#91;[GetUsageTotalsErrorBody](amazon_macie/errors/get_usage_totals_error.py)&#93;</code>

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

