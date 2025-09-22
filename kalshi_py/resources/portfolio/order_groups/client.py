import typing

from kalshi_py.resources.portfolio.order_groups.create import (
    AsyncCreateClient,
    CreateClient,
)
from kalshi_py.resources.portfolio.order_groups.reset import (
    AsyncResetClient,
    ResetClient,
)
from kalshi_py.types import models
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class OrderGroupsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.create = CreateClient(base_client=self._base_client)
        self.reset = ResetClient(base_client=self._base_client)

    def delete(
        self,
        *,
        order_group_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete Order Group

         Deletes an order group and cancels all orders within it. This permanently removes the group.

        DELETE /portfolio/order_groups/{order_group_id}

        Args:
            order_group_id: Order group ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.order_groups.delete(order_group_id="string")
        ```
        """
        return self._base_client.request(
            method="DELETE",
            path=f"/portfolio/order_groups/{order_group_id}",
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioOrderGroupsListResponse:
        """
        Get Order Groups

         Retrieves all order groups for the authenticated user.

        GET /portfolio/order_groups

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.order_groups.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/portfolio/order_groups",
            cast_to=models.PortfolioOrderGroupsListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        order_group_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrderGroupsGetResponse:
        """
        Get Order Group

         Retrieves details for a single order group including all order IDs and auto-cancel status.

        GET /portfolio/order_groups/{order_group_id}

        Args:
            order_group_id: Order group ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.order_groups.get(order_group_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/portfolio/order_groups/{order_group_id}",
            cast_to=models.PortfolioOrderGroupsGetResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncOrderGroupsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.create = AsyncCreateClient(base_client=self._base_client)
        self.reset = AsyncResetClient(base_client=self._base_client)

    async def delete(
        self,
        *,
        order_group_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete Order Group

         Deletes an order group and cancels all orders within it. This permanently removes the group.

        DELETE /portfolio/order_groups/{order_group_id}

        Args:
            order_group_id: Order group ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.order_groups.delete(order_group_id="string")
        ```
        """
        return await self._base_client.request(
            method="DELETE",
            path=f"/portfolio/order_groups/{order_group_id}",
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioOrderGroupsListResponse:
        """
        Get Order Groups

         Retrieves all order groups for the authenticated user.

        GET /portfolio/order_groups

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.order_groups.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/portfolio/order_groups",
            cast_to=models.PortfolioOrderGroupsListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        order_group_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrderGroupsGetResponse:
        """
        Get Order Group

         Retrieves details for a single order group including all order IDs and auto-cancel status.

        GET /portfolio/order_groups/{order_group_id}

        Args:
            order_group_id: Order group ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.order_groups.get(order_group_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/portfolio/order_groups/{order_group_id}",
            cast_to=models.PortfolioOrderGroupsGetResponse,
            request_options=request_options or default_request_options(),
        )
