# events.metadata

## Module Functions

### Get Event Metadata <a name="list"></a>

 Endpoint for getting metadata about an event by its ticker.  Returns only the metadata information for an event.

**API Endpoint**: `GET /events/{event_ticker}/metadata`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `event_ticker` | ✓ | Event ticker | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.events.metadata.list(event_ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.events.metadata.list(event_ticker="string")

```

#### Response

##### Type
[EventsMetadataListResponse](/kalshi_py/types/models/events_metadata_list_response.py)

##### Example
`{}`


