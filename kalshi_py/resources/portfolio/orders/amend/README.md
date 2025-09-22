# portfolio.orders.amend

## Module Functions

### Amend Order <a name="create"></a>

 Endpoint for amending the max number of fillable contracts and/or price in an existing order. Max fillable contracts is `remaining_count` + `fill_count`.

**API Endpoint**: `POST /portfolio/orders/{order_id}/amend`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `order_id` | ✓ | Order ID | `"string"` |
| `action` | ✗ | Specifies if this is a buy or sell order. Cannot be amended and is validated against original order. | `"buy"` |
| `client_order_id` | ✗ |  | `"string"` |
| `count` | ✗ | New total number of contracts for the order. This is the desired final count, not a delta. | `123` |
| `no_price` | ✗ |  | `123` |
| `no_price_dollars` | ✗ | Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent. | `"0.2300"` |
| `side` | ✗ | Side of the order (yes or no). Cannot be amended and is validated against original order. | `"no"` |
| `ticker` | ✗ | Market ticker. Cannot be amended and is validated against original order. | `"string"` |
| `updated_client_order_id` | ✗ |  | `"string"` |
| `yes_price` | ✗ |  | `123` |
| `yes_price_dollars` | ✗ | Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent. | `"0.2300"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.amend.create(
    order_id="string", no_price_dollars="0.2300", yes_price_dollars="0.2300"
)

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.amend.create(
    order_id="string", no_price_dollars="0.2300", yes_price_dollars="0.2300"
)

```

#### Response

##### Type
[PortfolioOrdersAmendCreateResponse](/kalshi_py/types/models/portfolio_orders_amend_create_response.py)

##### Example
`{}`


