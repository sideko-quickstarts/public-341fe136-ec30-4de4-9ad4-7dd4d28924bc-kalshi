# portfolio.positions

## Module Functions

### Get Positions <a name="list"></a>

 Endpoint for getting all market positions for the member.

**API Endpoint**: `GET /portfolio/positions`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `count_filter` | ✗ | Restricts the positions to those with any of following fields with non-zero values, as a comma separated list. The following values are accepted: position, total_traded, resting_order_count | `"string"` |
| `cursor` | ✗ | The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page. | `"string"` |
| `event_ticker` | ✗ | Event ticker of desired positions. | `"string"` |
| `limit` | ✗ | Parameter to specify the number of results per page. Defaults to 100. | `123` |
| `settlement_status` | ✗ | Settlement status of the markets to return. Defaults to unsettled. | `"string"` |
| `ticker` | ✗ | Ticker of desired positions. | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.positions.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.positions.list()

```

#### Response

##### Type
[PortfolioPositionsListResponse](/kalshi_py/types/models/portfolio_positions_list_response.py)

##### Example
`{}`


