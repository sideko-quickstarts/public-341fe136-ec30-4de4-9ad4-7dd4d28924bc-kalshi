import httpx
import typing

from kalshi_py.environment import Environment, _get_base_url
from kalshi_py.resources.api_keys import ApiKeysClient, AsyncApiKeysClient
from kalshi_py.resources.cached import AsyncCachedClient, CachedClient
from kalshi_py.resources.communications import (
    AsyncCommunicationsClient,
    CommunicationsClient,
)
from kalshi_py.resources.events import AsyncEventsClient, EventsClient
from kalshi_py.resources.exchange import AsyncExchangeClient, ExchangeClient
from kalshi_py.resources.incentive_programs import (
    AsyncIncentiveProgramsClient,
    IncentiveProgramsClient,
)
from kalshi_py.resources.markets import AsyncMarketsClient, MarketsClient
from kalshi_py.resources.milestones import AsyncMilestonesClient, MilestonesClient
from kalshi_py.resources.multivariate_event_collections import (
    AsyncMultivariateEventCollectionsClient,
    MultivariateEventCollectionsClient,
)
from kalshi_py.resources.portfolio import AsyncPortfolioClient, PortfolioClient
from kalshi_py.resources.series import AsyncSeriesClient, SeriesClient
from kalshi_py.resources.structured_targets import (
    AsyncStructuredTargetsClient,
    StructuredTargetsClient,
)
from make_api_request import AsyncBaseClient, SyncBaseClient


class Client:
    def __init__(
        self,
        *,
        timeout: typing.Optional[float] = 60,
        httpx_client: typing.Optional[httpx.Client] = None,
        base_url: typing.Optional[str] = None,
        environment: Environment = Environment.ENVIRONMENT,
    ):
        """Initialize root client"""
        self._base_client = SyncBaseClient(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            httpx_client=httpx.Client(timeout=timeout)
            if httpx_client is None
            else httpx_client,
        )
        self.api_keys = ApiKeysClient(base_client=self._base_client)
        self.communications = CommunicationsClient(base_client=self._base_client)
        self.portfolio = PortfolioClient(base_client=self._base_client)
        self.cached = CachedClient(base_client=self._base_client)
        self.events = EventsClient(base_client=self._base_client)
        self.exchange = ExchangeClient(base_client=self._base_client)
        self.incentive_programs = IncentiveProgramsClient(base_client=self._base_client)
        self.markets = MarketsClient(base_client=self._base_client)
        self.milestones = MilestonesClient(base_client=self._base_client)
        self.multivariate_event_collections = MultivariateEventCollectionsClient(
            base_client=self._base_client
        )
        self.series = SeriesClient(base_client=self._base_client)
        self.structured_targets = StructuredTargetsClient(base_client=self._base_client)


class AsyncClient:
    def __init__(
        self,
        *,
        timeout: typing.Optional[float] = 60,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        base_url: typing.Optional[str] = None,
        environment: Environment = Environment.ENVIRONMENT,
    ):
        """Initialize root client"""
        self._base_client = AsyncBaseClient(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            httpx_client=httpx.AsyncClient(timeout=timeout)
            if httpx_client is None
            else httpx_client,
        )
        self.api_keys = AsyncApiKeysClient(base_client=self._base_client)
        self.communications = AsyncCommunicationsClient(base_client=self._base_client)
        self.portfolio = AsyncPortfolioClient(base_client=self._base_client)
        self.cached = AsyncCachedClient(base_client=self._base_client)
        self.events = AsyncEventsClient(base_client=self._base_client)
        self.exchange = AsyncExchangeClient(base_client=self._base_client)
        self.incentive_programs = AsyncIncentiveProgramsClient(
            base_client=self._base_client
        )
        self.markets = AsyncMarketsClient(base_client=self._base_client)
        self.milestones = AsyncMilestonesClient(base_client=self._base_client)
        self.multivariate_event_collections = AsyncMultivariateEventCollectionsClient(
            base_client=self._base_client
        )
        self.series = AsyncSeriesClient(base_client=self._base_client)
        self.structured_targets = AsyncStructuredTargetsClient(
            base_client=self._base_client
        )
