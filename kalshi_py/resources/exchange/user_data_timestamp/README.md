# exchange.user_data_timestamp

## Module Functions

### Get User Data Timestamp <a name="list"></a>

 There is typically a short delay before exchange events are reflected in the API endpoints. Whenever possible, combine API responses to PUT/POST/DELETE requests with websocket data to obtain the most accurate view of the exchange state. This endpoint provides an approximate indication of when the data from the following endpoints was last validated: GetBalance, GetOrder(s), GetFills, GetPositions

**API Endpoint**: `GET /exchange/user_data_timestamp`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.exchange.user_data_timestamp.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.exchange.user_data_timestamp.list()

```

#### Response

##### Type
[ExchangeUserDataTimestampListResponse](/kalshi_py/types/models/exchange_user_data_timestamp_list_response.py)

##### Example
`{}`


