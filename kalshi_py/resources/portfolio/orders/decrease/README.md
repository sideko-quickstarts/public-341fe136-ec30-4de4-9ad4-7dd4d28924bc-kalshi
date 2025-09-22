# portfolio.orders.decrease

## Module Functions

### Decrease Order <a name="create"></a>

 Endpoint for decreasing the number of contracts in an existing order. This is the only kind of edit available on order quantity. Cancelling an order is equivalent to decreasing an order amount to zero.

**API Endpoint**: `POST /portfolio/orders/{order_id}/decrease`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `order_id` | ✓ | Order ID | `"string"` |
| `reduce_by` | ✗ | Number of contracts to decrease the order's count by. One of reduce_by or reduce_to must be provided. | `123` |
| `reduce_to` | ✗ | Number of contracts to decrease the order to. If the orders remaining count is lower, it does nothing. One of reduce_by or reduce_to must be provided. | `123` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.decrease.create(order_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.decrease.create(order_id="string")

```

#### Response

##### Type
[PortfolioOrdersDecreaseCreateResponse](/kalshi_py/types/models/portfolio_orders_decrease_create_response.py)

##### Example
`{}`


