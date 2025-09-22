# portfolio.order_groups

## Module Functions

### Delete Order Group <a name="delete"></a>

 Deletes an order group and cancels all orders within it. This permanently removes the group.

**API Endpoint**: `DELETE /portfolio/order_groups/{order_group_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `order_group_id` | ✓ | Order group ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.order_groups.delete(order_group_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.order_groups.delete(order_group_id="string")

```

### Get Order Groups <a name="list"></a>

 Retrieves all order groups for the authenticated user.

**API Endpoint**: `GET /portfolio/order_groups`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.order_groups.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.order_groups.list()

```

#### Response

##### Type
[PortfolioOrderGroupsListResponse](/kalshi_py/types/models/portfolio_order_groups_list_response.py)

##### Example
`{}`

### Get Order Group <a name="get"></a>

 Retrieves details for a single order group including all order IDs and auto-cancel status.

**API Endpoint**: `GET /portfolio/order_groups/{order_group_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `order_group_id` | ✓ | Order group ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.order_groups.get(order_group_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.order_groups.get(order_group_id="string")

```

#### Response

##### Type
[PortfolioOrderGroupsGetResponse](/kalshi_py/types/models/portfolio_order_groups_get_response.py)

##### Example
`{}`


## Submodules
- [create](create/README.md) - create
- [reset](reset/README.md) - reset

