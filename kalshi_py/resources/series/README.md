# series

## Module Functions

### Get Series List <a name="list"></a>

 Endpoint for getting data about multiple series with specified filters.  A series represents a template for recurring events that follow the same format and rules (e.g., "Monthly Jobs Report", "Weekly Initial Jobless Claims", "Daily Weather in NYC"). This endpoint allows you to browse and discover available series templates by category.

**API Endpoint**: `GET /series`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `category` | ✓ | Filter series by category. Returns only series belonging to the specified category. | `"string"` |
| `include_product_metadata` | ✗ | Include additional product metadata in the response for each series. | `True` |
| `tags` | ✗ | Comma separated list of tags to filter series by. If specified, only series containing at least one of these tags will be returned. | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.series.list(category="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.series.list(category="string")

```

#### Response

##### Type
[SeriesListResponse](/kalshi_py/types/models/series_list_response.py)

##### Example
`{}`

### Get Series <a name="get"></a>

 Endpoint for getting data about a specific series by its ticker.  A series represents a template for recurring events that follow the same format and rules (e.g., "Monthly Jobs Report", "Weekly Initial Jobless Claims", "Daily Weather in NYC"). Series define the structure, settlement sources, and metadata that will be applied to each recurring event instance within that series.

**API Endpoint**: `GET /series/{series_ticker}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `series_ticker` | ✓ | Series ticker - unique identifier for the specific series | `"string"` |

#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
res = client.series.get(series_ticker="string")

```

#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
res = await client.series.get(series_ticker="string")

```

#### Response

##### Type
[SeriesGetResponse](/kalshi_py/types/models/series_get_response.py)

##### Example
`{}`


## Submodules
- [markets](markets/README.md) - markets

