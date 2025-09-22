# portfolio.orders

## Module Functions

### Cancel Order <a name="delete"></a>

 Endpoint for canceling orders. The value for the orderId should match the id field of the order you want to decrease. Commonly, DELETE-type endpoints return 204 status with no body content on success. But we can't completely delete the order, as it may be partially filled already. Instead, the DeleteOrder endpoint reduce the order completely, essentially zeroing the remaining resting contracts on it. The zeroed order is returned on the response payload as a form of validation for the client.

**API Endpoint**: `DELETE /portfolio/orders/{order_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `order_id` | ✓ | Order ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.delete(order_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.delete(order_id="string")

```

#### Response

##### Type
[PortfolioOrdersDeleteResponse](/kalshi_py/types/models/portfolio_orders_delete_response.py)

##### Example
`{}`

### Get Orders <a name="list"></a>

 Endpoint for getting all orders for the member.

**API Endpoint**: `GET /portfolio/orders`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `cursor` | ✗ | The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page. | `"string"` |
| `event_ticker` | ✗ | Restricts the response to orders in a single event. | `"string"` |
| `limit` | ✗ | Parameter to specify the number of results per page. Defaults to 100. | `123` |
| `max_ts` | ✗ | Restricts the response to orders before a timestamp, formatted as a Unix Timestamp. | `123` |
| `min_ts` | ✗ | Restricts the response to orders after a timestamp, formatted as a Unix Timestamp. | `123` |
| `status` | ✗ | Restricts the response to orders that have a certain status: resting, canceled, or executed. | `"string"` |
| `ticker` | ✗ | Restricts the response to orders in a single market. | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.list()

```

#### Response

##### Type
[PortfolioOrdersListResponse](/kalshi_py/types/models/portfolio_orders_list_response.py)

##### Example
`{}`

### Get Order <a name="get"></a>

 Endpoint for getting a single order.

**API Endpoint**: `GET /portfolio/orders/{order_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `order_id` | ✓ | Order ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.get(order_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.get(order_id="string")

```

#### Response

##### Type
[PortfolioOrdersGetResponse](/kalshi_py/types/models/portfolio_orders_get_response.py)

##### Example
`{}`

### Create Order <a name="create"></a>

 Endpoint for submitting orders in a market.

**API Endpoint**: `POST /portfolio/orders`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `action` | ✗ | Specifies if this is a buy or sell order. | `"buy"` |
| `buy_max_cost` | ✗ |  | `123` |
| `client_order_id` | ✗ |  | `"string"` |
| `count` | ✗ | Number of contracts to be bought or sold. | `123` |
| `expiration_ts` | ✗ | Expiration time of the order, in unix seconds. If not supplied, the order won't expire until explicitly cancelled (GTC). If the time is in the past, the order will attempt to fill and cancel any remainder (IOC). If the time is in the future, the unfilled quantity will expire at the specified time. | `123` |
| `no_price` | ✗ |  | `123` |
| `no_price_dollars` | ✗ | Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent. | `"0.2300"` |
| `order_group_id` | ✗ |  | `"string"` |
| `post_only` | ✗ | If this flag is set to true, an order will be rejected if it crosses the spread and executes. | `True` |
| `self_trade_prevention_type` | ✗ |  | `"string"` |
| `sell_position_capped` | ✗ | SellPositionCapped prevents sell orders from exceeding your current position. This option can only be used with Immediate-or-Cancel (IoC) orders. | `True` |
| `sell_position_floor` | ✗ | SellPositionFloor will not let you flip position for a market order if set to 0. Deprecated: Use sell_position_capped instead. | `123` |
| `side` | ✗ | Specifies if this is a 'yes' or 'no' order. | `"no"` |
| `ticker` | ✗ | The ticker of the market the order will be placed in. | `"string"` |
| `time_in_force` | ✗ | Currently only 'fill_or_kill' and 'immediate_or_cancel' are supported. When not specified, defaults to GTC (Good Till Canceled) if no expiration_ts is provided, or GTT (Good Till Time) if expiration_ts is provided. | `"fill_or_kill"` |
| `type_` | ✗ | Specifies if this is a 'market' or a 'limit' order. Note that either the Yes Price or the No Price must be provided for limit orders. | `"limit"` |
| `yes_price` | ✗ |  | `123` |
| `yes_price_dollars` | ✗ | Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent. | `"0.2300"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.orders.create(
    no_price_dollars="0.2300", yes_price_dollars="0.2300"
)

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.orders.create(
    no_price_dollars="0.2300", yes_price_dollars="0.2300"
)

```

#### Response

##### Type
[PortfolioOrdersCreateResponse](/kalshi_py/types/models/portfolio_orders_create_response.py)

##### Example
`{}`


## Submodules
- [amend](amend/README.md) - amend
- [batched](batched/README.md) - batched
- [decrease](decrease/README.md) - decrease
- [queue_position](queue_position/README.md) - queue_position
- [queue_positions](queue_positions/README.md) - queue_positions

