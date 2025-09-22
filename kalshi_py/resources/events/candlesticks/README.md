# events.candlesticks

## Module Functions

### GET /events/{ticker}/candlesticks <a name="list"></a>

 End-point for returning aggregated data across all markets corresponding to an event.

**API Endpoint**: `GET /events/{ticker}/candlesticks`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `ticker` | ✓ | Ticker | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.events.candlesticks.list(ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.events.candlesticks.list(ticker="string")

```

#### Response

##### Type
[EventsCandlesticksListResponse](/kalshi_py/types/models/events_candlesticks_list_response.py)

##### Example
`{}`


