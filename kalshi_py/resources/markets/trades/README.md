# markets.trades

## Module Functions

### Get Trades <a name="list"></a>

 Endpoint for getting all trades for all markets.  A trade represents a completed transaction between two users on a specific market. Each trade includes the market ticker, price, quantity, and timestamp information.  This endpoint returns a paginated response. Use the 'limit' parameter to control page size (1-1000, defaults to 100). The response includes a 'cursor' field - pass this value in the 'cursor' parameter of your next request to get the next page. An empty cursor indicates no more pages are available.

**API Endpoint**: `GET /markets/trades`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `cursor` | ✗ | Pagination cursor. Use the cursor value returned from the previous response to get the next page of results. Leave empty for the first page. | `"string"` |
| `limit` | ✗ | Number of results per page. Defaults to 100. Maximum value is 1000. | `123` |
| `max_ts` | ✗ | Filter trades that occurred before this Unix timestamp. | `123` |
| `min_ts` | ✗ | Filter trades that occurred after this Unix timestamp. | `123` |
| `ticker` | ✗ | Filter trades by market ticker. Returns only trades for the specified market. | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.markets.trades.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.markets.trades.list()

```

#### Response

##### Type
[MarketsTradesListResponse](/kalshi_py/types/models/markets_trades_list_response.py)

##### Example
`{}`


