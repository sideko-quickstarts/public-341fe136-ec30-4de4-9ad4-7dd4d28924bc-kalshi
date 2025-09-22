# exchange.schedule

## Module Functions

### Get Exchange Schedule <a name="list"></a>

 Endpoint for getting the exchange schedule.

**API Endpoint**: `GET /exchange/schedule`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.exchange.schedule.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.exchange.schedule.list()

```

#### Response

##### Type
[ExchangeScheduleListResponse](/kalshi_py/types/models/exchange_schedule_list_response.py)

##### Example
`{}`


