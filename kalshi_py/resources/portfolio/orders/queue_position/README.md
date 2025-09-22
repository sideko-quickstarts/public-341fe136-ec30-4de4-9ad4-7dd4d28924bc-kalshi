# portfolio.orders.queue_position

## Module Functions

### Get Queue Position for Order <a name="list"></a>

 Endpoint for getting an order's queue position in the order book. This represents the amount of orders that need to be matched before this order receives a partial or full match. Queue position is determined using a price-time priority.

**API Endpoint**: `GET /portfolio/orders/{order_id}/queue_position`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `order_id` | ✓ | Order ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.queue_position.list(order_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.queue_position.list(order_id="string")

```

#### Response

##### Type
[PortfolioOrdersQueuePositionListResponse](/kalshi_py/types/models/portfolio_orders_queue_position_list_response.py)

##### Example
`{}`


