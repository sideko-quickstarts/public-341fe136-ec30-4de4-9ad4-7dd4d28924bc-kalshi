# Kalshi Trade API - Python

This documentation describes Kalshi's trading API (known as Trade API v2). By using this API, you agree to Kalshi's Developer Agreement.

## Getting Started


#### Synchronous Client

```python
from kalshi_py import Client

client = Client()
```



#### Asynchronous Client

```python
from kalshi_py import AsyncClient

client = AsyncClient()
```


## Module Documentation and Snippets


### [api_keys](kalshi_py/resources/api_keys/README.md)

* [create](kalshi_py/resources/api_keys/README.md#create) - Create API Key
* [delete](kalshi_py/resources/api_keys/README.md#delete) - Delete API Key
* [list](kalshi_py/resources/api_keys/README.md#list) - Get API Keys

### [api_keys.generate](kalshi_py/resources/api_keys/generate/README.md)

* [create](kalshi_py/resources/api_keys/generate/README.md#create) - Generate API Key

### [cached.events.forecast_history](kalshi_py/resources/cached/events/forecast_history/README.md)

* [list](kalshi_py/resources/cached/events/forecast_history/README.md#list) - GET /cached/events/{ticker}/forecast_history

### [communications.id](kalshi_py/resources/communications/id/README.md)

* [list](kalshi_py/resources/communications/id/README.md#list) - Get Communications ID

### [communications.quotes](kalshi_py/resources/communications/quotes/README.md)

* [create](kalshi_py/resources/communications/quotes/README.md#create) - Create Quote
* [delete](kalshi_py/resources/communications/quotes/README.md#delete) - Delete Quote
* [get](kalshi_py/resources/communications/quotes/README.md#get) - Get Quote
* [list](kalshi_py/resources/communications/quotes/README.md#list) - Get Quotes

### [communications.quotes.accept](kalshi_py/resources/communications/quotes/accept/README.md)

* [update](kalshi_py/resources/communications/quotes/accept/README.md#update) - Accept Quote

### [communications.quotes.confirm](kalshi_py/resources/communications/quotes/confirm/README.md)

* [update](kalshi_py/resources/communications/quotes/confirm/README.md#update) - Confirm Quote

### [communications.rfqs](kalshi_py/resources/communications/rfqs/README.md)

* [create](kalshi_py/resources/communications/rfqs/README.md#create) - Create RFQ
* [delete](kalshi_py/resources/communications/rfqs/README.md#delete) - Delete RFQ
* [get](kalshi_py/resources/communications/rfqs/README.md#get) - Get RFQ
* [list](kalshi_py/resources/communications/rfqs/README.md#list) - Get RFQs

### [events](kalshi_py/resources/events/README.md)

* [get](kalshi_py/resources/events/README.md#get) - Get Event
* [list](kalshi_py/resources/events/README.md#list) - Get Events

### [events.candlesticks](kalshi_py/resources/events/candlesticks/README.md)

* [list](kalshi_py/resources/events/candlesticks/README.md#list) - GET /events/{ticker}/candlesticks

### [events.metadata](kalshi_py/resources/events/metadata/README.md)

* [list](kalshi_py/resources/events/metadata/README.md#list) - Get Event Metadata

### [exchange.announcements](kalshi_py/resources/exchange/announcements/README.md)

* [list](kalshi_py/resources/exchange/announcements/README.md#list) - Get Exchange Announcements

### [exchange.schedule](kalshi_py/resources/exchange/schedule/README.md)

* [list](kalshi_py/resources/exchange/schedule/README.md#list) - Get Exchange Schedule

### [exchange.status](kalshi_py/resources/exchange/status/README.md)

* [list](kalshi_py/resources/exchange/status/README.md#list) - Get Exchange Status

### [exchange.user_data_timestamp](kalshi_py/resources/exchange/user_data_timestamp/README.md)

* [list](kalshi_py/resources/exchange/user_data_timestamp/README.md#list) - Get User Data Timestamp

### [incentive_programs](kalshi_py/resources/incentive_programs/README.md)

* [list](kalshi_py/resources/incentive_programs/README.md#list) - Get Volume Incentives

### [markets](kalshi_py/resources/markets/README.md)

* [get](kalshi_py/resources/markets/README.md#get) - Get Market
* [list](kalshi_py/resources/markets/README.md#list) - Get Markets

### [markets.orderbook](kalshi_py/resources/markets/orderbook/README.md)

* [list](kalshi_py/resources/markets/orderbook/README.md#list) - Get Market Order Book

### [markets.trades](kalshi_py/resources/markets/trades/README.md)

* [list](kalshi_py/resources/markets/trades/README.md#list) - Get Trades

### [milestones](kalshi_py/resources/milestones/README.md)

* [get](kalshi_py/resources/milestones/README.md#get) - Get Milestone
* [list](kalshi_py/resources/milestones/README.md#list) - Get Milestones

### [multivariate_event_collections](kalshi_py/resources/multivariate_event_collections/README.md)

* [create](kalshi_py/resources/multivariate_event_collections/README.md#create) - Create Market In Multivariate Event Collection
* [get](kalshi_py/resources/multivariate_event_collections/README.md#get) - Get Multivariate Event Collection
* [list](kalshi_py/resources/multivariate_event_collections/README.md#list) - Get Multivariate Event Collections

### [multivariate_event_collections.lookup](kalshi_py/resources/multivariate_event_collections/lookup/README.md)

* [list](kalshi_py/resources/multivariate_event_collections/lookup/README.md#list) - Get Multivariate Event Collection Lookup History
* [update](kalshi_py/resources/multivariate_event_collections/lookup/README.md#update) - Lookup Tickers For Market In Multivariate Event Collection

### [portfolio.balance](kalshi_py/resources/portfolio/balance/README.md)

* [list](kalshi_py/resources/portfolio/balance/README.md#list) - Get Balance

### [portfolio.fills](kalshi_py/resources/portfolio/fills/README.md)

* [list](kalshi_py/resources/portfolio/fills/README.md#list) - Get Fills

### [portfolio.order_groups](kalshi_py/resources/portfolio/order_groups/README.md)

* [delete](kalshi_py/resources/portfolio/order_groups/README.md#delete) - Delete Order Group
* [get](kalshi_py/resources/portfolio/order_groups/README.md#get) - Get Order Group
* [list](kalshi_py/resources/portfolio/order_groups/README.md#list) - Get Order Groups

### [portfolio.order_groups.create](kalshi_py/resources/portfolio/order_groups/create/README.md)

* [create](kalshi_py/resources/portfolio/order_groups/create/README.md#create) - Create Order Group

### [portfolio.order_groups.reset](kalshi_py/resources/portfolio/order_groups/reset/README.md)

* [update](kalshi_py/resources/portfolio/order_groups/reset/README.md#update) - Reset Order Group

### [portfolio.orders](kalshi_py/resources/portfolio/orders/README.md)

* [create](kalshi_py/resources/portfolio/orders/README.md#create) - Create Order
* [delete](kalshi_py/resources/portfolio/orders/README.md#delete) - Cancel Order
* [get](kalshi_py/resources/portfolio/orders/README.md#get) - Get Order
* [list](kalshi_py/resources/portfolio/orders/README.md#list) - Get Orders

### [portfolio.orders.amend](kalshi_py/resources/portfolio/orders/amend/README.md)

* [create](kalshi_py/resources/portfolio/orders/amend/README.md#create) - Amend Order

### [portfolio.orders.batched](kalshi_py/resources/portfolio/orders/batched/README.md)

* [create](kalshi_py/resources/portfolio/orders/batched/README.md#create) - Batch Create Orders
* [delete](kalshi_py/resources/portfolio/orders/batched/README.md#delete) - Batch Cancel Orders

### [portfolio.orders.decrease](kalshi_py/resources/portfolio/orders/decrease/README.md)

* [create](kalshi_py/resources/portfolio/orders/decrease/README.md#create) - Decrease Order

### [portfolio.orders.queue_position](kalshi_py/resources/portfolio/orders/queue_position/README.md)

* [list](kalshi_py/resources/portfolio/orders/queue_position/README.md#list) - Get Queue Position for Order

### [portfolio.orders.queue_positions](kalshi_py/resources/portfolio/orders/queue_positions/README.md)

* [list](kalshi_py/resources/portfolio/orders/queue_positions/README.md#list) - Get Queue Positions for Orders

### [portfolio.positions](kalshi_py/resources/portfolio/positions/README.md)

* [list](kalshi_py/resources/portfolio/positions/README.md#list) - Get Positions

### [portfolio.settlements](kalshi_py/resources/portfolio/settlements/README.md)

* [list](kalshi_py/resources/portfolio/settlements/README.md#list) - Get Settlements

### [portfolio.summary.total_resting_order_value](kalshi_py/resources/portfolio/summary/total_resting_order_value/README.md)

* [list](kalshi_py/resources/portfolio/summary/total_resting_order_value/README.md#list) - Get Portfolio Resting Order Total Value

### [series](kalshi_py/resources/series/README.md)

* [get](kalshi_py/resources/series/README.md#get) - Get Series
* [list](kalshi_py/resources/series/README.md#list) - Get Series List

### [series.markets.candlesticks](kalshi_py/resources/series/markets/candlesticks/README.md)

* [list](kalshi_py/resources/series/markets/candlesticks/README.md#list) - Get Market Candlesticks

### [structured_targets](kalshi_py/resources/structured_targets/README.md)

* [get](kalshi_py/resources/structured_targets/README.md#get) - Get Structured Target
* [list](kalshi_py/resources/structured_targets/README.md#list) - Get Structured Targets
<!-- MODULE DOCS END -->
