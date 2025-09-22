# events

## Module Functions

### Get Events <a name="list"></a>

 Endpoint for getting data about all events.  An event represents a real-world occurrence that can be traded on, such as an election, sports game, or economic indicator release. Events contain one or more markets where users can place trades on different outcomes.  This endpoint returns a paginated response. Use the 'limit' parameter to control page size (1-200, defaults to 100). The response includes a 'cursor' field - pass this value in the 'cursor' parameter of your next request to get the next page. An empty cursor indicates no more pages are available.

**API Endpoint**: `GET /events`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `cursor` | ✗ | Parameter to specify the pagination cursor. Use the cursor value returned from the previous response to get the next page of results. Leave empty for the first page. | `"string"` |
| `limit` | ✗ | Parameter to specify the number of results per page. Defaults to 100. Maximum value is 200. | `123` |
| `min_close_ts` | ✗ | Filter events with at least one market with close timestamp greater than this Unix timestamp (in seconds). | `123` |
| `series_ticker` | ✗ | Filter events by series ticker. Returns only events belonging to the specified series. | `"string"` |
| `status` | ✗ | Filter by event status. Possible values: 'open', 'closed', 'settled'. Leave empty to return events with any status. | `"string"` |
| `with_nested_markets` | ✗ | Parameter to specify if nested markets should be included in the response. When true, each event will include a 'markets' field containing a list of Market objects associated with that event. | `True` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.events.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.events.list()

```

#### Response

##### Type
[EventsListResponse](/kalshi_py/types/models/events_list_response.py)

##### Example
`{}`

### Get Event <a name="get"></a>

 Endpoint for getting data about an event by its ticker.  An event represents a real-world occurrence that can be traded on, such as an election, sports game, or economic indicator release. Events contain one or more markets where users can place trades on different outcomes.

**API Endpoint**: `GET /events/{event_ticker}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `event_ticker` | ✓ | Event ticker | `"string"` |
| `with_nested_markets` | ✗ | If true, markets are included within the event object. If false (default), markets are returned as a separate top-level field in the response. | `True` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.events.get(event_ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.events.get(event_ticker="string")

```

#### Response

##### Type
[EventsGetResponse](/kalshi_py/types/models/events_get_response.py)

##### Example
`{}`


## Submodules
- [candlesticks](candlesticks/README.md) - candlesticks
- [metadata](metadata/README.md) - metadata

