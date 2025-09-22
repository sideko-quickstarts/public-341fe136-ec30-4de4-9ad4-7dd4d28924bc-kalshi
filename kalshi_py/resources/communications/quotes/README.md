# communications.quotes

## Module Functions

### Delete Quote <a name="delete"></a>

 Endpoint for deleting a quote, which means it can no longer be accepted.

**API Endpoint**: `DELETE /communications/quotes/{quote_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `quote_id` | ✓ | Quote ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.quotes.delete(quote_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.quotes.delete(quote_id="string")

```

### Get Quotes <a name="list"></a>

 Endpoint for getting quotes

**API Endpoint**: `GET /communications/quotes`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.quotes.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.quotes.list()

```

#### Response

##### Type
[CommunicationsQuotesListResponse](/kalshi_py/types/models/communications_quotes_list_response.py)

##### Example
`{}`

### Get Quote <a name="get"></a>

 Endpoint for getting a particular quote

**API Endpoint**: `GET /communications/quotes/{quote_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `quote_id` | ✓ | Quote ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.quotes.get(quote_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.quotes.get(quote_id="string")

```

#### Response

##### Type
[CommunicationsQuotesGetResponse](/kalshi_py/types/models/communications_quotes_get_response.py)

##### Example
`{}`

### Create Quote <a name="create"></a>

 Endpoint for creating a quote in response to an RFQ

**API Endpoint**: `POST /communications/quotes`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `no_bid` | ✗ | Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent. | `"0.2300"` |
| `rest_remainder` | ✗ | Whether to rest the remainder of the quote after execution. | `True` |
| `rfq_id` | ✗ |  | `"string"` |
| `yes_bid` | ✗ | Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent. | `"0.2300"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.quotes.create(no_bid="0.2300", yes_bid="0.2300")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.quotes.create(no_bid="0.2300", yes_bid="0.2300")

```

#### Response

##### Type
[CommunicationsQuotesCreateResponse](/kalshi_py/types/models/communications_quotes_create_response.py)

##### Example
`{}`


## Submodules
- [accept](accept/README.md) - accept
- [confirm](confirm/README.md) - confirm

