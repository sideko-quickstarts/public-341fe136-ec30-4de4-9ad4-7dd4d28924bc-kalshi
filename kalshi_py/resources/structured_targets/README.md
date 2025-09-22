# structured_targets

## Module Functions

### Get Structured Targets <a name="list"></a>

 Endpoint for getting data about structured targets.

**API Endpoint**: `GET /structured_targets`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `competition` | ✗ | Competition filter | `"string"` |
| `cursor` | ✗ | Pagination cursor | `"string"` |
| `page_size` | ✗ | Page size (min: 1, max: 2000) | `123` |
| `type_` | ✗ | Type of structured target | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.structured_targets.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.structured_targets.list()

```

#### Response

##### Type
[StructuredTargetsListResponse](/kalshi_py/types/models/structured_targets_list_response.py)

##### Example
`{}`

### Get Structured Target <a name="get"></a>

 Endpoint for getting data about a specific structured target by its ID.

**API Endpoint**: `GET /structured_targets/{structured_target_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `structured_target_id` | ✓ | Structured Target ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.structured_targets.get(structured_target_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.structured_targets.get(structured_target_id="string")

```

#### Response

##### Type
[StructuredTargetsGetResponse](/kalshi_py/types/models/structured_targets_get_response.py)

##### Example
`{}`


