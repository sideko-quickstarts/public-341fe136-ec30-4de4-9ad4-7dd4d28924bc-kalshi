# series.markets.candlesticks

## Module Functions

### Get Market Candlesticks <a name="list"></a>

 Endpoint for getting historical candlestick data for a specific market.  Candlesticks provide OHLC (Open, High, Low, Close) price data aggregated over specific time intervals. Each candlestick represents the price movement during that period, including opening and closing prices, as well as the highest and lowest prices reached.  The period_interval determines the time length of each candlestick and must be one of: 1 (1 minute), 60 (1 hour), or 1440 (1 day). The start_ts and end_ts parameters define the time range for the data.

**API Endpoint**: `GET /series/{series_ticker}/markets/{ticker}/candlesticks`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `end_ts` | ✓ | End timestamp (Unix timestamp). Candlesticks will include those ending on or before this time. | `123` |
| `period_interval` | ✓ | Time period length of each candlestick in minutes. Valid values: 1 (1 minute), 60 (1 hour), 1440 (1 day). | `123` |
| `series_ticker` | ✓ | Series ticker - the series that contains the target market | `"string"` |
| `start_ts` | ✓ | Start timestamp (Unix timestamp). Candlesticks will include those ending on or after this time. | `123` |
| `ticker` | ✓ | Market ticker - unique identifier for the specific market | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.series.markets.candlesticks.list(
    end_ts=123,
    period_interval=123,
    series_ticker="string",
    start_ts=123,
    ticker="string",
)

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.series.markets.candlesticks.list(
    end_ts=123,
    period_interval=123,
    series_ticker="string",
    start_ts=123,
    ticker="string",
)

```

#### Response

##### Type
[SeriesMarketsCandlesticksListResponse](/kalshi_py/types/models/series_markets_candlesticks_list_response.py)

##### Example
`{}`


