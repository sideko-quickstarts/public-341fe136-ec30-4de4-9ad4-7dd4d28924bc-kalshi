import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class TotalRestingOrderValueClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioSummaryTotalRestingOrderValueListResponse:
        """
        Get Portfolio Resting Order Total Value

         Endpoint for getting the total value, in cents, of resting orders. This endpoint is only intended for use by FCM members (rare). Note: If you're uncertain about this endpoint, it likely does not apply to you.

        GET /portfolio/summary/total_resting_order_value

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.summary.total_resting_order_value.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/portfolio/summary/total_resting_order_value",
            cast_to=models.PortfolioSummaryTotalRestingOrderValueListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncTotalRestingOrderValueClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioSummaryTotalRestingOrderValueListResponse:
        """
        Get Portfolio Resting Order Total Value

         Endpoint for getting the total value, in cents, of resting orders. This endpoint is only intended for use by FCM members (rare). Note: If you're uncertain about this endpoint, it likely does not apply to you.

        GET /portfolio/summary/total_resting_order_value

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.summary.total_resting_order_value.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/portfolio/summary/total_resting_order_value",
            cast_to=models.PortfolioSummaryTotalRestingOrderValueListResponse,
            request_options=request_options or default_request_options(),
        )
