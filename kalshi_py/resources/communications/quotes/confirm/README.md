# communications.quotes.confirm

## Module Functions

### Confirm Quote <a name="update"></a>

 Endpoint for confirming a quote. This will start a timer for order execution

**API Endpoint**: `PUT /communications/quotes/{quote_id}/confirm`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `quote_id` | ✓ | Quote ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.quotes.confirm.update(quote_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.quotes.confirm.update(quote_id="string")

```


