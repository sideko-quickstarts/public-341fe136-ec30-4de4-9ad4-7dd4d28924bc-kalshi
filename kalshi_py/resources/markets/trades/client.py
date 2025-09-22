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


class TradesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        max_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MarketsTradesListResponse:
        """
        Get Trades

         Endpoint for getting all trades for all markets.  A trade represents a completed transaction between two users on a specific market. Each trade includes the market ticker, price, quantity, and timestamp information.  This endpoint returns a paginated response. Use the 'limit' parameter to control page size (1-1000, defaults to 100). The response includes a 'cursor' field - pass this value in the 'cursor' parameter of your next request to get the next page. An empty cursor indicates no more pages are available.

        GET /markets/trades

        Args:
            cursor: Pagination cursor. Use the cursor value returned from the previous response to get the next page of results. Leave empty for the first page.
            limit: Number of results per page. Defaults to 100. Maximum value is 1000.
            max_ts: Filter trades that occurred before this Unix timestamp.
            min_ts: Filter trades that occurred after this Unix timestamp.
            ticker: Filter trades by market ticker. Returns only trades for the specified market.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.markets.trades.list()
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
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(max_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "max_ts",
                to_encodable(item=max_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(min_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_ts",
                to_encodable(item=min_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ticker",
                to_encodable(item=ticker, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/markets/trades",
            query_params=_query,
            cast_to=models.MarketsTradesListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncTradesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        max_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MarketsTradesListResponse:
        """
        Get Trades

         Endpoint for getting all trades for all markets.  A trade represents a completed transaction between two users on a specific market. Each trade includes the market ticker, price, quantity, and timestamp information.  This endpoint returns a paginated response. Use the 'limit' parameter to control page size (1-1000, defaults to 100). The response includes a 'cursor' field - pass this value in the 'cursor' parameter of your next request to get the next page. An empty cursor indicates no more pages are available.

        GET /markets/trades

        Args:
            cursor: Pagination cursor. Use the cursor value returned from the previous response to get the next page of results. Leave empty for the first page.
            limit: Number of results per page. Defaults to 100. Maximum value is 1000.
            max_ts: Filter trades that occurred before this Unix timestamp.
            min_ts: Filter trades that occurred after this Unix timestamp.
            ticker: Filter trades by market ticker. Returns only trades for the specified market.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.markets.trades.list()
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
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(max_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "max_ts",
                to_encodable(item=max_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(min_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_ts",
                to_encodable(item=min_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ticker",
                to_encodable(item=ticker, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/markets/trades",
            query_params=_query,
            cast_to=models.MarketsTradesListResponse,
            request_options=request_options or default_request_options(),
        )
