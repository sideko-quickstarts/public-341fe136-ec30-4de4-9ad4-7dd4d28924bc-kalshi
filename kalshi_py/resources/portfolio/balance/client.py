import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class BalanceClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioBalanceListResponse:
        """
        Get Balance

         Endpoint for getting the balance of a member. The balance value is returned in cents.

        GET /portfolio/balance

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.balance.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/portfolio/balance",
            cast_to=models.PortfolioBalanceListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncBalanceClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioBalanceListResponse:
        """
        Get Balance

         Endpoint for getting the balance of a member. The balance value is returned in cents.

        GET /portfolio/balance

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.balance.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/portfolio/balance",
            cast_to=models.PortfolioBalanceListResponse,
            request_options=request_options or default_request_options(),
        )
