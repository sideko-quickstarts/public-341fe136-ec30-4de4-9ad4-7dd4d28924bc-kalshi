import typing

from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class QueuePositionClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, order_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioOrdersQueuePositionListResponse:
        """
        Get Queue Position for Order

         Endpoint for getting an order's queue position in the order book. This represents the amount of orders that need to be matched before this order receives a partial or full match. Queue position is determined using a price-time priority.

        GET /portfolio/orders/{order_id}/queue_position

        Args:
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.queue_position.list(order_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/portfolio/orders/{order_id}/queue_position",
            cast_to=models.PortfolioOrdersQueuePositionListResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncQueuePositionClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, order_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioOrdersQueuePositionListResponse:
        """
        Get Queue Position for Order

         Endpoint for getting an order's queue position in the order book. This represents the amount of orders that need to be matched before this order receives a partial or full match. Queue position is determined using a price-time priority.

        GET /portfolio/orders/{order_id}/queue_position

        Args:
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.queue_position.list(order_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/portfolio/orders/{order_id}/queue_position",
            cast_to=models.PortfolioOrdersQueuePositionListResponse,
            request_options=request_options or default_request_options(),
        )
