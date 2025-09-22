import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    QueryParams,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    encode_query_param,
    to_encodable,
    type_utils,
)


class QueuePositionsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        market_tickers: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersQueuePositionsListResponse:
        """
        Get Queue Positions for Orders

         Endpoint for getting queue positions for all resting orders. Queue position represents the number of contracts that need to be matched before an order receives a partial or full match, determined using price-time priority.

        GET /portfolio/orders/queue_positions

        Args:
            event_ticker: Event ticker to filter by
            market_tickers: Comma-separated list of market tickers to filter by
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.queue_positions.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "event_ticker",
                to_encodable(item=event_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(market_tickers, type_utils.NotGiven):
            encode_query_param(
                _query,
                "market_tickers",
                to_encodable(item=market_tickers, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/portfolio/orders/queue_positions",
            query_params=_query,
            cast_to=models.PortfolioOrdersQueuePositionsListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncQueuePositionsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        market_tickers: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersQueuePositionsListResponse:
        """
        Get Queue Positions for Orders

         Endpoint for getting queue positions for all resting orders. Queue position represents the number of contracts that need to be matched before an order receives a partial or full match, determined using price-time priority.

        GET /portfolio/orders/queue_positions

        Args:
            event_ticker: Event ticker to filter by
            market_tickers: Comma-separated list of market tickers to filter by
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.queue_positions.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "event_ticker",
                to_encodable(item=event_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(market_tickers, type_utils.NotGiven):
            encode_query_param(
                _query,
                "market_tickers",
                to_encodable(item=market_tickers, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/portfolio/orders/queue_positions",
            query_params=_query,
            cast_to=models.PortfolioOrdersQueuePositionsListResponse,
            request_options=request_options or default_request_options(),
        )
