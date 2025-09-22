# portfolio.summary.total_resting_order_value

## Module Functions

### Get Portfolio Resting Order Total Value <a name="list"></a>

 Endpoint for getting the total value, in cents, of resting orders. This endpoint is only intended for use by FCM members (rare). Note: If you're uncertain about this endpoint, it likely does not apply to you.

**API Endpoint**: `GET /portfolio/summary/total_resting_order_value`

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.portfolio.summary.total_resting_order_value.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.portfolio.summary.total_resting_order_value.list()

```

#### Response

##### Type
[PortfolioSummaryTotalRestingOrderValueListResponse](/kalshi_py/types/models/portfolio_summary_total_resting_order_value_list_response.py)

##### Example
`{}`


