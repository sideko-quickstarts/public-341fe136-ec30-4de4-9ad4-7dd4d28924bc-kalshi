# portfolio.orders.batched

## Module Functions

### Batch Cancel Orders <a name="delete"></a>

 Endpoint for cancelling up to 20 orders at once. Available to members with advanced access only.

**API Endpoint**: `DELETE /portfolio/orders/batched`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `ids` | ✗ | An array of order IDs to cancel. | `["string"]` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.batched.delete()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.batched.delete()

```

#### Response

##### Type
[PortfolioOrdersBatchedDeleteResponse](/kalshi_py/types/models/portfolio_orders_batched_delete_response.py)

##### Example
`{}`

### Batch Create Orders <a name="create"></a>

 Endpoint for submitting a batch of orders. Each order in the batch is counted against the total rate limit for order operations. Consequently, the size of the batch is capped by the current per-second rate-limit configuration applicable to the user. At the moment of writing, the limit is 20 orders per batch. Available to members with advanced access only.

**API Endpoint**: `POST /portfolio/orders/batched`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `orders` | ✗ | An array of individual orders to place. | `[{"no_price_dollars": "0.2300", "yes_price_dollars": "0.2300"}]` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.batched.create()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.batched.create()

```

#### Response

##### Type
[PortfolioOrdersBatchedCreateResponse](/kalshi_py/types/models/portfolio_orders_batched_create_response.py)

##### Example
`{}`


