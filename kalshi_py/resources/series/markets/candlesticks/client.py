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
)


class CandlesticksClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        end_ts: int,
        period_interval: int,
        series_ticker: str,
        start_ts: int,
        ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.SeriesMarketsCandlesticksListResponse:
        """
        Get Market Candlesticks

         Endpoint for getting historical candlestick data for a specific market.  Candlesticks provide OHLC (Open, High, Low, Close) price data aggregated over specific time intervals. Each candlestick represents the price movement during that period, including opening and closing prices, as well as the highest and lowest prices reached.  The period_interval determines the time length of each candlestick and must be one of: 1 (1 minute), 60 (1 hour), or 1440 (1 day). The start_ts and end_ts parameters define the time range for the data.

        GET /series/{series_ticker}/markets/{ticker}/candlesticks

        Args:
            end_ts: End timestamp (Unix timestamp). Candlesticks will include those ending on or before this time.
            period_interval: Time period length of each candlestick in minutes. Valid values: 1 (1 minute), 60 (1 hour), 1440 (1 day).
            series_ticker: Series ticker - the series that contains the target market
            start_ts: Start timestamp (Unix timestamp). Candlesticks will include those ending on or after this time.
            ticker: Market ticker - unique identifier for the specific market
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.series.markets.candlesticks.list(
            end_ts=123,
            period_interval=123,
            series_ticker="string",
            start_ts=123,
            ticker="string",
        )
        ```
        """
        _query: QueryParams = {}
        encode_query_param(
            _query,
            "end_ts",
            to_encodable(item=end_ts, dump_with=int),
            style="form",
            explode=True,
        )
        encode_query_param(
            _query,
            "period_interval",
            to_encodable(item=period_interval, dump_with=int),
            style="form",
            explode=True,
        )
        encode_query_param(
            _query,
            "start_ts",
            to_encodable(item=start_ts, dump_with=int),
            style="form",
            explode=True,
        )
        return self._base_client.request(
            method="GET",
            path=f"/series/{series_ticker}/markets/{ticker}/candlesticks",
            query_params=_query,
            cast_to=models.SeriesMarketsCandlesticksListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncCandlesticksClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        end_ts: int,
        period_interval: int,
        series_ticker: str,
        start_ts: int,
        ticker: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.SeriesMarketsCandlesticksListResponse:
        """
        Get Market Candlesticks

         Endpoint for getting historical candlestick data for a specific market.  Candlesticks provide OHLC (Open, High, Low, Close) price data aggregated over specific time intervals. Each candlestick represents the price movement during that period, including opening and closing prices, as well as the highest and lowest prices reached.  The period_interval determines the time length of each candlestick and must be one of: 1 (1 minute), 60 (1 hour), or 1440 (1 day). The start_ts and end_ts parameters define the time range for the data.

        GET /series/{series_ticker}/markets/{ticker}/candlesticks

        Args:
            end_ts: End timestamp (Unix timestamp). Candlesticks will include those ending on or before this time.
            period_interval: Time period length of each candlestick in minutes. Valid values: 1 (1 minute), 60 (1 hour), 1440 (1 day).
            series_ticker: Series ticker - the series that contains the target market
            start_ts: Start timestamp (Unix timestamp). Candlesticks will include those ending on or after this time.
            ticker: Market ticker - unique identifier for the specific market
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.series.markets.candlesticks.list(
            end_ts=123,
            period_interval=123,
            series_ticker="string",
            start_ts=123,
            ticker="string",
        )
        ```
        """
        _query: QueryParams = {}
        encode_query_param(
            _query,
            "end_ts",
            to_encodable(item=end_ts, dump_with=int),
            style="form",
            explode=True,
        )
        encode_query_param(
            _query,
            "period_interval",
            to_encodable(item=period_interval, dump_with=int),
            style="form",
            explode=True,
        )
        encode_query_param(
            _query,
            "start_ts",
            to_encodable(item=start_ts, dump_with=int),
            style="form",
            explode=True,
        )
        return await self._base_client.request(
            method="GET",
            path=f"/series/{series_ticker}/markets/{ticker}/candlesticks",
            query_params=_query,
            cast_to=models.SeriesMarketsCandlesticksListResponse,
            request_options=request_options or default_request_options(),
        )
