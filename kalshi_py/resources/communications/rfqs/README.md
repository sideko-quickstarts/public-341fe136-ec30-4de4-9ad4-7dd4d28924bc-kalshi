# communications.rfqs

## Module Functions

### Delete RFQ <a name="delete"></a>

 Endpoint for deleting an RFQ by ID

**API Endpoint**: `DELETE /communications/rfqs/{rfq_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `rfq_id` | ✓ | RFQ ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.rfqs.delete(rfq_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.rfqs.delete(rfq_id="string")

```

### Get RFQs <a name="list"></a>

 Endpoint for getting RFQs

**API Endpoint**: `GET /communications/rfqs`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.rfqs.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.rfqs.list()

```

#### Response

##### Type
[CommunicationsRfqsListResponse](/kalshi_py/types/models/communications_rfqs_list_response.py)

##### Example
`{}`

### Get RFQ <a name="get"></a>

 Endpoint for getting a single RFQ by id

**API Endpoint**: `GET /communications/rfqs/{rfq_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `rfq_id` | ✓ | RFQ ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.rfqs.get(rfq_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.rfqs.get(rfq_id="string")

```

#### Response

##### Type
[CommunicationsRfqsGetResponse](/kalshi_py/types/models/communications_rfqs_get_response.py)

##### Example
`{}`

### Create RFQ <a name="create"></a>

 Endpoint for creating a new RFQ

**API Endpoint**: `POST /communications/rfqs`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `contracts` | ✗ | The number of contracts for the RFQ. | `123` |
| `market_ticker` | ✗ | The ticker of the market for which to create an RFQ. | `"string"` |
| `rest_remainder` | ✗ | Whether to rest the remainder of the RFQ after execution. | `True` |
| `target_cost_centi_cents` | ✗ |  | `123` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.rfqs.create()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.rfqs.create()

```

#### Response

##### Type
[CommunicationsRfqsCreateResponse](/kalshi_py/types/models/communications_rfqs_create_response.py)

##### Example
`{}`


