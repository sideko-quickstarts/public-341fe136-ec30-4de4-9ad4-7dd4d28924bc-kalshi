import typing

from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class ResetClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def update(
        self,
        *,
        order_group_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Reset Order Group

         Resets the order group's matched contracts counter to zero, allowing new orders to be placed again after the limit was hit.

        PUT /portfolio/order_groups/{order_group_id}/reset

        Args:
            order_group_id: Order group ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.order_groups.reset.update(order_group_id="string")
        ```
        """
        return self._base_client.request(
            method="PUT",
            path=f"/portfolio/order_groups/{order_group_id}/reset",
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )


class AsyncResetClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def update(
        self,
        *,
        order_group_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Reset Order Group

         Resets the order group's matched contracts counter to zero, allowing new orders to be placed again after the limit was hit.

        PUT /portfolio/order_groups/{order_group_id}/reset

        Args:
            order_group_id: Order group ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.order_groups.reset.update(order_group_id="string")
        ```
        """
        return await self._base_client.request(
            method="PUT",
            path=f"/portfolio/order_groups/{order_group_id}/reset",
            cast_to=typing.Dict[str, typing.Any],
            request_options=request_options or default_request_options(),
        )
