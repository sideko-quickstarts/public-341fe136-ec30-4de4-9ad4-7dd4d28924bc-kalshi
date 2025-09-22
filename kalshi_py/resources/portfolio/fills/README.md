# portfolio.fills

## Module Functions

### Get Fills <a name="list"></a>

 Endpoint for getting all fills for the member. A fill is when a trade you have is matched.

**API Endpoint**: `GET /portfolio/fills`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `cursor` | ✗ | The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page. | `"string"` |
| `limit` | ✗ | Parameter to specify the number of results per page. Defaults to 100. | `123` |
| `max_ts` | ✗ | Restricts the response to trades before a timestamp. | `123` |
| `min_ts` | ✗ | Restricts the response to trades after a timestamp. | `123` |
| `order_id` | ✗ | Restricts the response to trades related to a specific order. | `"string"` |
| `ticker` | ✗ | Restricts the response to trades in a specific market. | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.fills.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.fills.list()

```

#### Response

##### Type
[PortfolioFillsListResponse](/kalshi_py/types/models/portfolio_fills_list_response.py)

##### Example
`{}`


