import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class ScheduleClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.ExchangeScheduleListResponse:
        """
        Get Exchange Schedule

         Endpoint for getting the exchange schedule.

        GET /exchange/schedule

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.exchange.schedule.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/exchange/schedule",
            cast_to=models.ExchangeScheduleListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncScheduleClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.ExchangeScheduleListResponse:
        """
        Get Exchange Schedule

         Endpoint for getting the exchange schedule.

        GET /exchange/schedule

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.exchange.schedule.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/exchange/schedule",
            cast_to=models.ExchangeScheduleListResponse,
            request_options=request_options or default_request_options(),
        )
