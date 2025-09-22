from kalshi_py.resources.cached.events import AsyncEventsClient, EventsClient
from make_api_request import AsyncBaseClient, SyncBaseClient


class CachedClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.events = EventsClient(base_client=self._base_client)


class AsyncCachedClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.events = AsyncEventsClient(base_client=self._base_client)
