# markets.orderbook

## Module Functions

### Get Market Order Book <a name="list"></a>

 Endpoint for getting the current order book for a specific market.  The order book shows all active bid orders for both yes and no sides of a binary market. It returns yes bids and no bids only (no asks are returned). This is because in binary markets, a bid for yes at price X is equivalent to an ask for no at price (100-X). For example, a yes bid at 7Â¢ is the same as a no ask at 93Â¢, with identical contract sizes.  Each side shows price levels with their corresponding quantities and order counts, organized from best to worst prices.

**API Endpoint**: `GET /markets/{ticker}/orderbook`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `ticker` | ✓ | Market ticker - unique identifier for the specific market | `"string"` |
| `depth` | ✗ | Maximum number of price levels to return per side (yes bids/no bids). Defaults to all levels. Maximum value is 100. | `123` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.markets.orderbook.list(ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.markets.orderbook.list(ticker="string")

```

#### Response

##### Type
[MarketsOrderbookListResponse](/kalshi_py/types/models/markets_orderbook_list_response.py)

##### Example
`{}`


