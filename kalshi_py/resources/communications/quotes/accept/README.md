# communications.quotes.accept

## Module Functions

### Accept Quote <a name="update"></a>

 Endpoint for accepting a quote. This will require the quoter to confirm

**API Endpoint**: `PUT /communications/quotes/{quote_id}/accept`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `quote_id` | ✓ | Quote ID | `"string"` |
| `accepted_side` | ✗ | The side of the quote to accept (yes or no). | `"no"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.communications.quotes.accept.update(quote_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.communications.quotes.accept.update(quote_id="string")

```


