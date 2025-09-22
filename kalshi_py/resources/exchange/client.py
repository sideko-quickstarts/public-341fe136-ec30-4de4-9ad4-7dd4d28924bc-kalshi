from kalshi_py.resources.exchange.announcements import (
    AnnouncementsClient,
    AsyncAnnouncementsClient,
)
from kalshi_py.resources.exchange.schedule import AsyncScheduleClient, ScheduleClient
from kalshi_py.resources.exchange.status import AsyncStatusClient, StatusClient
from kalshi_py.resources.exchange.user_data_timestamp import (
    AsyncUserDataTimestampClient,
    UserDataTimestampClient,
)
from make_api_request import AsyncBaseClient, SyncBaseClient


class ExchangeClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.announcements = AnnouncementsClient(base_client=self._base_client)
        self.schedule = ScheduleClient(base_client=self._base_client)
        self.status = StatusClient(base_client=self._base_client)
        self.user_data_timestamp = UserDataTimestampClient(
            base_client=self._base_client
        )


class AsyncExchangeClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.announcements = AsyncAnnouncementsClient(base_client=self._base_client)
        self.schedule = AsyncScheduleClient(base_client=self._base_client)
        self.status = AsyncStatusClient(base_client=self._base_client)
        self.user_data_timestamp = AsyncUserDataTimestampClient(
            base_client=self._base_client
        )
