# api_keys.generate

## Module Functions

### Generate API Key <a name="create"></a>

 Endpoint for generating a new API key with an automatically created key pair.  This endpoint generates both a public and private RSA key pair. The public key is stored on the platform, while the private key is returned to the user and must be stored securely. The private key cannot be retrieved again.

**API Endpoint**: `POST /api_keys/generate`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `name` | ✗ | Name for the API key. This helps identify the key's purpose. | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.api_keys.generate.create()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.api_keys.generate.create()

```

#### Response

##### Type
[ApiKeysGenerateCreateResponse](/kalshi_py/types/models/api_keys_generate_create_response.py)

##### Example
`{}`


