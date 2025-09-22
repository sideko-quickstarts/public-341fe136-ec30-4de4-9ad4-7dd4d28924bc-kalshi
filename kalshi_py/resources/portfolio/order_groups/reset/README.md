# portfolio.order_groups.reset

## Module Functions

### Reset Order Group <a name="update"></a>

 Resets the order group's matched contracts counter to zero, allowing new orders to be placed again after the limit was hit.

**API Endpoint**: `PUT /portfolio/order_groups/{order_group_id}/reset`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `order_group_id` | ✓ | Order group ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.order_groups.reset.update(order_group_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.order_groups.reset.update(order_group_id="string")

```


