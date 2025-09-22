import typing

from kalshi_py.resources.markets.orderbook import AsyncOrderbookClient, OrderbookClient
from kalshi_py.resources.markets.trades import AsyncTradesClient, TradesClient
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


class MarketsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.trades = TradesClient(base_client=self._base_client)
        self.orderbook = OrderbookClient(base_client=self._base_client)

    def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        max_close_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_close_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        series_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        status: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        tickers: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MarketsListResponse:
        """
        Get Markets

         Endpoint for listing and discovering markets on Kalshi. A market represents a specific binary outcome within an event that users can trade on (e.g., "Will candidate X win?"). Markets have yes/no positions, current prices, volume, and settlement rules. This endpoint returns a paginated response. Use the 'limit' parameter to control page size (1-1000, defaults to 100). The response includes a 'cursor' field - pass this value in the 'cursor' parameter of your next request to get the next page. An empty cursor indicates no more pages are available.

        GET /markets

        Args:
            cursor: Pagination cursor. Use the cursor value returned from the previous response to get the next page of results. Leave empty for the first page.
            event_ticker: Filter markets by event ticker. Returns only markets belonging to the specified event.
            limit: Number of results per page. Defaults to 100. Maximum value is 1000.
            max_close_ts: Filter markets that close before this Unix timestamp.
            min_close_ts: Filter markets that close after this Unix timestamp.
            series_ticker: Filter markets by series ticker. Returns only markets belonging to events in the specified series.
            status: Filter by market status. Comma-separated list. Possible values: 'unopened', 'open', 'closed', 'settled'. Leave empty to return markets with any status.
            tickers: Filter by specific market tickers. Comma-separated list of market tickers to retrieve.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.markets.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(cursor, type_utils.NotGiven):
            encode_query_param(
                _query,
                "cursor",
                to_encodable(item=cursor, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "event_ticker",
                to_encodable(item=event_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(max_close_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "max_close_ts",
                to_encodable(item=max_close_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(min_close_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_close_ts",
                to_encodable(item=min_close_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(series_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "series_ticker",
                to_encodable(item=series_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(status, type_utils.NotGiven):
            encode_query_param(
                _query,
                "status",
                to_encodable(item=status, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(tickers, type_utils.NotGiven):
            encode_query_param(
                _query,
                "tickers",
                to_encodable(item=tickers, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/markets",
            query_params=_query,
            cast_to=models.MarketsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, ticker: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.MarketsGetResponse:
        """
        Get Market

         Endpoint for getting data about a specific market by its ticker. A market represents a specific binary outcome within an event that users can trade on (e.g., "Will candidate X win?"). Markets have yes/no positions, current prices, volume, and settlement rules.

        GET /markets/{ticker}

        Args:
            ticker: Market ticker - unique identifier for the specific market
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.markets.get(ticker="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/markets/{ticker}",
            cast_to=models.MarketsGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncMarketsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.trades = AsyncTradesClient(base_client=self._base_client)
        self.orderbook = AsyncOrderbookClient(base_client=self._base_client)

    async def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        max_close_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_close_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        series_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        status: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        tickers: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MarketsListResponse:
        """
        Get Markets

         Endpoint for listing and discovering markets on Kalshi. A market represents a specific binary outcome within an event that users can trade on (e.g., "Will candidate X win?"). Markets have yes/no positions, current prices, volume, and settlement rules. This endpoint returns a paginated response. Use the 'limit' parameter to control page size (1-1000, defaults to 100). The response includes a 'cursor' field - pass this value in the 'cursor' parameter of your next request to get the next page. An empty cursor indicates no more pages are available.

        GET /markets

        Args:
            cursor: Pagination cursor. Use the cursor value returned from the previous response to get the next page of results. Leave empty for the first page.
            event_ticker: Filter markets by event ticker. Returns only markets belonging to the specified event.
            limit: Number of results per page. Defaults to 100. Maximum value is 1000.
            max_close_ts: Filter markets that close before this Unix timestamp.
            min_close_ts: Filter markets that close after this Unix timestamp.
            series_ticker: Filter markets by series ticker. Returns only markets belonging to events in the specified series.
            status: Filter by market status. Comma-separated list. Possible values: 'unopened', 'open', 'closed', 'settled'. Leave empty to return markets with any status.
            tickers: Filter by specific market tickers. Comma-separated list of market tickers to retrieve.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.markets.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(cursor, type_utils.NotGiven):
            encode_query_param(
                _query,
                "cursor",
                to_encodable(item=cursor, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "event_ticker",
                to_encodable(item=event_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(max_close_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "max_close_ts",
                to_encodable(item=max_close_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(min_close_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_close_ts",
                to_encodable(item=min_close_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(series_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "series_ticker",
                to_encodable(item=series_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(status, type_utils.NotGiven):
            encode_query_param(
                _query,
                "status",
                to_encodable(item=status, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(tickers, type_utils.NotGiven):
            encode_query_param(
                _query,
                "tickers",
                to_encodable(item=tickers, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/markets",
            query_params=_query,
            cast_to=models.MarketsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, ticker: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.MarketsGetResponse:
        """
        Get Market

         Endpoint for getting data about a specific market by its ticker. A market represents a specific binary outcome within an event that users can trade on (e.g., "Will candidate X win?"). Markets have yes/no positions, current prices, volume, and settlement rules.

        GET /markets/{ticker}

        Args:
            ticker: Market ticker - unique identifier for the specific market
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.markets.get(ticker="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/markets/{ticker}",
            cast_to=models.MarketsGetResponse,
            request_options=request_options or default_request_options(),
        )
