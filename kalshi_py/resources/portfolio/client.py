from kalshi_py.resources.portfolio.balance import AsyncBalanceClient, BalanceClient
from kalshi_py.resources.portfolio.fills import AsyncFillsClient, FillsClient
from kalshi_py.resources.portfolio.order_groups import (
    AsyncOrderGroupsClient,
    OrderGroupsClient,
)
from kalshi_py.resources.portfolio.orders import AsyncOrdersClient, OrdersClient
from kalshi_py.resources.portfolio.positions import (
    AsyncPositionsClient,
    PositionsClient,
)
from kalshi_py.resources.portfolio.settlements import (
    AsyncSettlementsClient,
    SettlementsClient,
)
from kalshi_py.resources.portfolio.summary import AsyncSummaryClient, SummaryClient
from make_api_request import AsyncBaseClient, SyncBaseClient


class PortfolioClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.order_groups = OrderGroupsClient(base_client=self._base_client)
        self.orders = OrdersClient(base_client=self._base_client)
        self.balance = BalanceClient(base_client=self._base_client)
        self.fills = FillsClient(base_client=self._base_client)
        self.positions = PositionsClient(base_client=self._base_client)
        self.settlements = SettlementsClient(base_client=self._base_client)
        self.summary = SummaryClient(base_client=self._base_client)


class AsyncPortfolioClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.order_groups = AsyncOrderGroupsClient(base_client=self._base_client)
        self.orders = AsyncOrdersClient(base_client=self._base_client)
        self.balance = AsyncBalanceClient(base_client=self._base_client)
        self.fills = AsyncFillsClient(base_client=self._base_client)
        self.positions = AsyncPositionsClient(base_client=self._base_client)
        self.settlements = AsyncSettlementsClient(base_client=self._base_client)
        self.summary = AsyncSummaryClient(base_client=self._base_client)
