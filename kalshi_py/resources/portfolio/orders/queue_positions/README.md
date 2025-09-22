# portfolio.orders.queue_positions

## Module Functions

### Get Queue Positions for Orders <a name="list"></a>

 Endpoint for getting queue positions for all resting orders. Queue position represents the number of contracts that need to be matched before an order receives a partial or full match, determined using price-time priority.

**API Endpoint**: `GET /portfolio/orders/queue_positions`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `event_ticker` | ✗ | Event ticker to filter by | `"string"` |
| `market_tickers` | ✗ | Comma-separated list of market tickers to filter by | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.queue_positions.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.queue_positions.list()

```

#### Response

##### Type
[PortfolioOrdersQueuePositionsListResponse](/kalshi_py/types/models/portfolio_orders_queue_positions_list_response.py)

##### Example
`{}`


