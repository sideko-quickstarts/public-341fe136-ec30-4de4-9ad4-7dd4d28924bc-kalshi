# api_keys

## Module Functions

### Delete API Key <a name="delete"></a>

 Endpoint for deleting an existing API key.  This endpoint permanently deletes an API key. Once deleted, the key can no longer be used for authentication. This action cannot be undone.

**API Endpoint**: `DELETE /api_keys/{api_key}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `api_key` | ✓ | API key ID to delete | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.api_keys.delete(api_key="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.api_keys.delete(api_key="string")

```

### Get API Keys <a name="list"></a>

 Endpoint for retrieving all API keys associated with the authenticated user.  API keys allow programmatic access to the platform without requiring username/password authentication. Each key has a unique identifier and name.

**API Endpoint**: `GET /api_keys`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.api_keys.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.api_keys.list()

```

#### Response

##### Type
[ApiKeysListResponse](/kalshi_py/types/models/api_keys_list_response.py)

##### Example
`{}`

### Create API Key <a name="create"></a>

 Endpoint for creating a new API key with a user-provided public key.  This endpoint allows users with Premier or Market Maker API usage levels to create API keys by providing their own RSA public key. The platform will use this public key to verify signatures on API requests.

**API Endpoint**: `POST /api_keys`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `name` | ✗ | Name for the API key. This helps identify the key's purpose. | `"string"` |
| `public_key` | ✗ | RSA public key in PEM format. This will be used to verify signatures on API requests. | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.api_keys.create()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.api_keys.create()

```

#### Response

##### Type
[ApiKeysCreateResponse](/kalshi_py/types/models/api_keys_create_response.py)

##### Example
`{}`


## Submodules
- [generate](generate/README.md) - generate

