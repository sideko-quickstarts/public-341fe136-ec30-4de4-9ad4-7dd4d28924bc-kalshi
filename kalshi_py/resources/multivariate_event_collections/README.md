# multivariate_event_collections

## Module Functions

### Get Multivariate Event Collections <a name="list"></a>

 Endpoint for getting data about multivariate event collections.

**API Endpoint**: `GET /multivariate_event_collections`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.multivariate_event_collections.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.multivariate_event_collections.list()

```

#### Response

##### Type
[MultivariateEventCollectionsListResponse](/kalshi_py/types/models/multivariate_event_collections_list_response.py)

##### Example
`{}`

### Get Multivariate Event Collection <a name="get"></a>

 Endpoint for getting data about a multivariate event collection by its ticker.

**API Endpoint**: `GET /multivariate_event_collections/{collection_ticker}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `collection_ticker` | ✓ | Collection ticker | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.multivariate_event_collections.get(collection_ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.multivariate_event_collections.get(collection_ticker="string")

```

#### Response

##### Type
[MultivariateEventCollectionsGetResponse](/kalshi_py/types/models/multivariate_event_collections_get_response.py)

##### Example
`{}`

### Create Market In Multivariate Event Collection <a name="create"></a>

 Endpoint for looking up an individual market in a multivariate event collection. This endpoint must be hit at least once before trading or looking up a market.

**API Endpoint**: `POST /multivariate_event_collections/{collection_ticker}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `collection_ticker` | ✓ | Collection ticker | `"string"` |
| `selected_markets` | ✗ | List of selected markets that act as parameters to determine which market is created. | `[{}]` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.multivariate_event_collections.create(collection_ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.multivariate_event_collections.create(collection_ticker="string")

```

#### Response

##### Type
[MultivariateEventCollectionsCreateResponse](/kalshi_py/types/models/multivariate_event_collections_create_response.py)

##### Example
`{}`


## Submodules
- [lookup](lookup/README.md) - lookup

