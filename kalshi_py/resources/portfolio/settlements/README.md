# portfolio.settlements

## Module Functions

### Get Settlements <a name="list"></a>

 Endpoint for getting the member's settlements historical track.

**API Endpoint**: `GET /portfolio/settlements`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `cursor` | ✗ | The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page. | `"string"` |
| `event_ticker` | ✗ | Restricts the response to settlements in a single event. | `"string"` |
| `limit` | ✗ | Parameter to specify the number of results per page. Defaults to 100. | `123` |
| `max_ts` | ✗ | Restricts the response to settlements before a timestamp. | `123` |
| `min_ts` | ✗ | Restricts the response to settlements after a timestamp. | `123` |
| `ticker` | ✗ | Restricts the response to settlements in a specific market. | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.settlements.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.settlements.list()

```

#### Response

##### Type
[PortfolioSettlementsListResponse](/kalshi_py/types/models/portfolio_settlements_list_response.py)

##### Example
`{}`


