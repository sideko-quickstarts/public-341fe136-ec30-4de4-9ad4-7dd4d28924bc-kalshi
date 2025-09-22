from kalshi_py.resources.cached.events.forecast_history import (
    AsyncForecastHistoryClient,
    ForecastHistoryClient,
)
from make_api_request import AsyncBaseClient, SyncBaseClient


class EventsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.forecast_history = ForecastHistoryClient(base_client=self._base_client)


class AsyncEventsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.forecast_history = AsyncForecastHistoryClient(
            base_client=self._base_client
        )
