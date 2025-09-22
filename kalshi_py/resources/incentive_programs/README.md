# incentive_programs

## Module Functions

### Get Volume Incentives <a name="list"></a>

 List volume incentives with optional filters. Volume incentives are rewards programs for trading activity on specific markets.

**API Endpoint**: `GET /incentive_programs`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `limit` | ✗ | Number of results per page. Defaults to 100. Maximum value is 10000. | `123` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.incentive_programs.list()

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.incentive_programs.list()

```

#### Response

##### Type
[IncentiveProgramsListResponse](/kalshi_py/types/models/incentive_programs_list_response.py)

##### Example
`{}`


