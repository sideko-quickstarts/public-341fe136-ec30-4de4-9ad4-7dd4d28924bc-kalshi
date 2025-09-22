# multivariate_event_collections.lookup

## Module Functions

### Get Multivariate Event Collection Lookup History <a name="list"></a>

 Endpoint for retrieving which markets in an event collection were recently looked up.

**API Endpoint**: `GET /multivariate_event_collections/{collection_ticker}/lookup`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `collection_ticker` | ✓ | Collection ticker | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.multivariate_event_collections.lookup.list(collection_ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.multivariate_event_collections.lookup.list(
    collection_ticker="string"
)

```

#### Response

##### Type
[MultivariateEventCollectionsLookupListResponse](/kalshi_py/types/models/multivariate_event_collections_lookup_list_response.py)

##### Example
`{}`

### Lookup Tickers For Market In Multivariate Event Collection <a name="update"></a>

 Endpoint for looking up an individual market in a multivariate event collection. If CreateMarketInMultivariateEventCollection has never been hit with that variable combination before, this will return a 404.

**API Endpoint**: `PUT /multivariate_event_collections/{collection_ticker}/lookup`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `collection_ticker` | ✓ | Collection ticker | `"string"` |
| `selected_markets` | ✗ | List of selected markets that act as parameters to determine which market is produced. | `[{}]` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.multivariate_event_collections.lookup.update(collection_ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.multivariate_event_collections.lookup.update(
    collection_ticker="string"
)

```

#### Response

##### Type
[MultivariateEventCollectionsLookupUpdateResponse](/kalshi_py/types/models/multivariate_event_collections_lookup_update_response.py)

##### Example
`{}`


