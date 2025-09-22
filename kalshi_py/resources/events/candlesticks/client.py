import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class CandlesticksClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, ticker: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.EventsCandlesticksListResponse:
        """
         End-point for returning aggregated data across all markets corresponding to an event.

        GET /events/{ticker}/candlesticks

        Args:
            ticker: Ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.events.candlesticks.list(ticker="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/events/{ticker}/candlesticks",
            cast_to=models.EventsCandlesticksListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncCandlesticksClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, ticker: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.EventsCandlesticksListResponse:
        """
         End-point for returning aggregated data across all markets corresponding to an event.

        GET /events/{ticker}/candlesticks

        Args:
            ticker: Ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.events.candlesticks.list(ticker="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/events/{ticker}/candlesticks",
            cast_to=models.EventsCandlesticksListResponse,
            request_options=request_options or default_request_options(),
        )
