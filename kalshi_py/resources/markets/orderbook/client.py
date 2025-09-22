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


class OrderbookClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        ticker: str,
        depth: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MarketsOrderbookListResponse:
        """
        Get Market Order Book

         Endpoint for getting the current order book for a specific market.  The order book shows all active bid orders for both yes and no sides of a binary market. It returns yes bids and no bids only (no asks are returned). This is because in binary markets, a bid for yes at price X is equivalent to an ask for no at price (100-X). For example, a yes bid at 7Â¢ is the same as a no ask at 93Â¢, with identical contract sizes.  Each side shows price levels with their corresponding quantities and order counts, organized from best to worst prices.

        GET /markets/{ticker}/orderbook

        Args:
            depth: Maximum number of price levels to return per side (yes bids/no bids). Defaults to all levels. Maximum value is 100.
            ticker: Market ticker - unique identifier for the specific market
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.markets.orderbook.list(ticker="string")
        ```
        """
        _query: QueryParams = {}
        if not isinstance(depth, type_utils.NotGiven):
            encode_query_param(
                _query,
                "depth",
                to_encodable(item=depth, dump_with=int),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path=f"/markets/{ticker}/orderbook",
            query_params=_query,
            cast_to=models.MarketsOrderbookListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncOrderbookClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        ticker: str,
        depth: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.MarketsOrderbookListResponse:
        """
        Get Market Order Book

         Endpoint for getting the current order book for a specific market.  The order book shows all active bid orders for both yes and no sides of a binary market. It returns yes bids and no bids only (no asks are returned). This is because in binary markets, a bid for yes at price X is equivalent to an ask for no at price (100-X). For example, a yes bid at 7Â¢ is the same as a no ask at 93Â¢, with identical contract sizes.  Each side shows price levels with their corresponding quantities and order counts, organized from best to worst prices.

        GET /markets/{ticker}/orderbook

        Args:
            depth: Maximum number of price levels to return per side (yes bids/no bids). Defaults to all levels. Maximum value is 100.
            ticker: Market ticker - unique identifier for the specific market
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.markets.orderbook.list(ticker="string")
        ```
        """
        _query: QueryParams = {}
        if not isinstance(depth, type_utils.NotGiven):
            encode_query_param(
                _query,
                "depth",
                to_encodable(item=depth, dump_with=int),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path=f"/markets/{ticker}/orderbook",
            query_params=_query,
            cast_to=models.MarketsOrderbookListResponse,
            request_options=request_options or default_request_options(),
        )
