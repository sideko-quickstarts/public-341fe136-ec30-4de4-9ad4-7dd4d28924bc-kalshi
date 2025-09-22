from kalshi_py.resources.portfolio.summary.total_resting_order_value import (
    AsyncTotalRestingOrderValueClient,
    TotalRestingOrderValueClient,
)
from make_api_request import AsyncBaseClient, SyncBaseClient


class SummaryClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.total_resting_order_value = TotalRestingOrderValueClient(
            base_client=self._base_client
        )


class AsyncSummaryClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.total_resting_order_value = AsyncTotalRestingOrderValueClient(
            base_client=self._base_client
        )
