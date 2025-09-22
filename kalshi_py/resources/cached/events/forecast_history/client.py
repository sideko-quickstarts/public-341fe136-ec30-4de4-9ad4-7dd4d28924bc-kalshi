import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class ForecastHistoryClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, ticker: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CachedEventsForecastHistoryListResponse:
        """
         End-point for getting the historical raw and formatted forecast numbers for an event. See the response body for full information on what is returned. Data is cached and so is slightly lagged.

        GET /cached/events/{ticker}/forecast_history

        Args:
            ticker: Ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.cached.events.forecast_history.list(ticker="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/cached/events/{ticker}/forecast_history",
            cast_to=models.CachedEventsForecastHistoryListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncForecastHistoryClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, ticker: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.CachedEventsForecastHistoryListResponse:
        """
         End-point for getting the historical raw and formatted forecast numbers for an event. See the response body for full information on what is returned. Data is cached and so is slightly lagged.

        GET /cached/events/{ticker}/forecast_history

        Args:
            ticker: Ticker
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.cached.events.forecast_history.list(ticker="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/cached/events/{ticker}/forecast_history",
            cast_to=models.CachedEventsForecastHistoryListResponse,
            request_options=request_options or default_request_options(),
        )
