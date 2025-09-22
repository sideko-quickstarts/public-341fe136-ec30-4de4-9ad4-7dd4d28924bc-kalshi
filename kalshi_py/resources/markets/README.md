# markets

## Module Functions

### Get Markets <a name="list"></a>

 Endpoint for listing and discovering markets on Kalshi. A market represents a specific binary outcome within an event that users can trade on (e.g., "Will candidate X win?"). Markets have yes/no positions, current prices, volume, and settlement rules. This endpoint returns a paginated response. Use the 'limit' parameter to control page size (1-1000, defaults to 100). The response includes a 'cursor' field - pass this value in the 'cursor' parameter of your next request to get the next page. An empty cursor indicates no more pages are available.

**API Endpoint**: `GET /markets`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `cursor` | ✗ | Pagination cursor. Use the cursor value returned from the previous response to get the next page of results. Leave empty for the first page. | `"string"` |
| `event_ticker` | ✗ | Filter markets by event ticker. Returns only markets belonging to the specified event. | `"string"` |
| `limit` | ✗ | Number of results per page. Defaults to 100. Maximum value is 1000. | `123` |
| `max_close_ts` | ✗ | Filter markets that close before this Unix timestamp. | `123` |
| `min_close_ts` | ✗ | Filter markets that close after this Unix timestamp. | `123` |
| `series_ticker` | ✗ | Filter markets by series ticker. Returns only markets belonging to events in the specified series. | `"string"` |
| `status` | ✗ | Filter by market status. Comma-separated list. Possible values: 'unopened', 'open', 'closed', 'settled'. Leave empty to return markets with any status. | `"string"` |
| `tickers` | ✗ | Filter by specific market tickers. Comma-separated list of market tickers to retrieve. | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.markets.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.markets.list()

```

#### Response

##### Type
[MarketsListResponse](/kalshi_py/types/models/markets_list_response.py)

##### Example
`{}`

### Get Market <a name="get"></a>

 Endpoint for getting data about a specific market by its ticker. A market represents a specific binary outcome within an event that users can trade on (e.g., "Will candidate X win?"). Markets have yes/no positions, current prices, volume, and settlement rules.

**API Endpoint**: `GET /markets/{ticker}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `ticker` | ✓ | Market ticker - unique identifier for the specific market | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.markets.get(ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.markets.get(ticker="string")

```

#### Response

##### Type
[MarketsGetResponse](/kalshi_py/types/models/markets_get_response.py)

##### Example
`{}`


## Submodules
- [orderbook](orderbook/README.md) - orderbook
- [trades](trades/README.md) - trades

