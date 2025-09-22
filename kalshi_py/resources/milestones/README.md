# milestones

## Module Functions

### Get Milestones <a name="list"></a>

 Endpoint for getting data about milestones with optional filtering.

**API Endpoint**: `GET /milestones`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `limit` | ✓ | Number of milestones to return per page | `123` |
| `category` | ✗ | Filter by milestone category | `"string"` |
| `competition` | ✗ | Filter by competition | `"string"` |
| `cursor` | ✗ | Pagination cursor. Use the cursor value returned from the previous response to get the next page of results | `"string"` |
| `minimum_start_date` | ✗ | Minimum start date to filter milestones. Format: RFC3339 timestamp | `"string"` |
| `related_event_ticker` | ✗ | Filter by related event ticker | `"string"` |
| `type_` | ✗ | Filter by milestone type | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.milestones.list(limit=123)

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.milestones.list(limit=123)

```

#### Response

##### Type
[MilestonesListResponse](/kalshi_py/types/models/milestones_list_response.py)

##### Example
`{}`

### Get Milestone <a name="get"></a>

 Endpoint for getting data about a specific milestone by its ID.

**API Endpoint**: `GET /milestones/{milestone_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `milestone_id` | ✓ | Milestone ID | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.milestones.get(milestone_id="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.milestones.get(milestone_id="string")

```

#### Response

##### Type
[MilestonesGetResponse](/kalshi_py/types/models/milestones_get_response.py)

##### Example
`{}`


