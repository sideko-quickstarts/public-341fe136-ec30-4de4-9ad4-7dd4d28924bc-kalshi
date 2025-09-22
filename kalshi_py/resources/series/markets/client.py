from kalshi_py.resources.series.markets.candlesticks import (
    AsyncCandlesticksClient,
    CandlesticksClient,
)
from make_api_request import AsyncBaseClient, SyncBaseClient


class MarketsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.candlesticks = CandlesticksClient(base_client=self._base_client)


class AsyncMarketsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.candlesticks = AsyncCandlesticksClient(base_client=self._base_client)
