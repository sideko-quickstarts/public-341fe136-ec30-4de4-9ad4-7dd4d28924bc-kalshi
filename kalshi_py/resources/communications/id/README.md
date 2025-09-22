# communications.id

## Module Functions

### Get Communications ID <a name="list"></a>

 Endpoint for getting the communications ID of the logged-in user.

**API Endpoint**: `GET /communications/id`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.id.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.id.list()

```

#### Response

##### Type
[CommunicationsIdListResponse](/kalshi_py/types/models/communications_id_list_response.py)

##### Example
`{}`


