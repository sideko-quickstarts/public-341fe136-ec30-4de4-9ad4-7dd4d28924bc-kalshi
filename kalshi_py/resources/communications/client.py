from kalshi_py.resources.communications.id import AsyncIdClient, IdClient
from kalshi_py.resources.communications.quotes import AsyncQuotesClient, QuotesClient
from kalshi_py.resources.communications.rfqs import AsyncRfqsClient, RfqsClient
from make_api_request import AsyncBaseClient, SyncBaseClient


class CommunicationsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.quotes = QuotesClient(base_client=self._base_client)
        self.rfqs = RfqsClient(base_client=self._base_client)
        self.id = IdClient(base_client=self._base_client)


class AsyncCommunicationsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.quotes = AsyncQuotesClient(base_client=self._base_client)
        self.rfqs = AsyncRfqsClient(base_client=self._base_client)
        self.id = AsyncIdClient(base_client=self._base_client)
