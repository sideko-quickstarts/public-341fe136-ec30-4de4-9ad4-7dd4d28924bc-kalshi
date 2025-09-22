# exchange.status

## Module Functions

### Get Exchange Status <a name="list"></a>

 Endpoint for getting the exchange status.

**API Endpoint**: `GET /exchange/status`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.exchange.status.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.exchange.status.list()

```

#### Response

##### Type
[ExchangeStatusListResponse](/kalshi_py/types/models/exchange_status_list_response.py)

##### Example
`{}`


