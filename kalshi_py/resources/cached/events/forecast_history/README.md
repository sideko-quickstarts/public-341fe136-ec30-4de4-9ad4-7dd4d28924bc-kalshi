# cached.events.forecast_history

## Module Functions

### GET /cached/events/{ticker}/forecast_history <a name="list"></a>

 End-point for getting the historical raw and formatted forecast numbers for an event. See the response body for full information on what is returned. Data is cached and so is slightly lagged.

**API Endpoint**: `GET /cached/events/{ticker}/forecast_history`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `ticker` | ✓ | Ticker | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.cached.events.forecast_history.list(ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.cached.events.forecast_history.list(ticker="string")

```

#### Response

##### Type
[CachedEventsForecastHistoryListResponse](/kalshi_py/types/models/cached_events_forecast_history_list_response.py)

##### Example
`{}`


