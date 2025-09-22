# portfolio.balance

## Module Functions

### Get Balance <a name="list"></a>

 Endpoint for getting the balance of a member. The balance value is returned in cents.

**API Endpoint**: `GET /portfolio/balance`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.balance.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.balance.list()

```

#### Response

##### Type
[PortfolioBalanceListResponse](/kalshi_py/types/models/portfolio_balance_list_response.py)

##### Example
`{}`


