# portfolio.order_groups.create

## Module Functions

### Create Order Group <a name="create"></a>

 Creates a new order group with a contracts limit. When the limit is hit, all orders in the group are cancelled and no new orders can be placed until reset.

**API Endpoint**: `POST /portfolio/order_groups/create`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `contracts_limit` | ✗ | Specifies the maximum number of contracts that can be matched within this group. | `123` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.order_groups.create.create()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.order_groups.create.create()

```

#### Response

##### Type
[PortfolioOrderGroupsCreateCreateResponse](/kalshi_py/types/models/portfolio_order_groups_create_create_response.py)

##### Example
`{}`


