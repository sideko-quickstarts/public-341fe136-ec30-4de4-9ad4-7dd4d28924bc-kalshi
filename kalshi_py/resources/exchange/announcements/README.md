# exchange.announcements

## Module Functions

### Get Exchange Announcements <a name="list"></a>

 Endpoint for getting all exchange-wide announcements.

**API Endpoint**: `GET /exchange/announcements`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.exchange.announcements.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.exchange.announcements.list()

```

#### Response

##### Type
[ExchangeAnnouncementsListResponse](/kalshi_py/types/models/exchange_announcements_list_response.py)

##### Example
`{}`


