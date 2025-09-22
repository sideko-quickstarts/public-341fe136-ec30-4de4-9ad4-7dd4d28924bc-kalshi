import typing

from kalshi_py.types import models, params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


class DecreaseClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def create(
        self,
        *,
        order_id: str,
        reduce_by: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        reduce_to: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersDecreaseCreateResponse:
        """
        Decrease Order

         Endpoint for decreasing the number of contracts in an existing order. This is the only kind of edit available on order quantity. Cancelling an order is equivalent to decreasing an order amount to zero.

        POST /portfolio/orders/{order_id}/decrease

        Args:
            reduce_by: Number of contracts to decrease the order's count by. One of reduce_by or reduce_to must be provided.
            reduce_to: Number of contracts to decrease the order to. If the orders remaining count is lower, it does nothing. One of reduce_by or reduce_to must be provided.
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.decrease.create(order_id="string")
        ```
        """
        _json = to_encodable(
            item={"reduce_by": reduce_by, "reduce_to": reduce_to},
            dump_with=params._SerializerPortfolioOrdersDecreaseCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path=f"/portfolio/orders/{order_id}/decrease",
            json=_json,
            cast_to=models.PortfolioOrdersDecreaseCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncDecreaseClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def create(
        self,
        *,
        order_id: str,
        reduce_by: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        reduce_to: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersDecreaseCreateResponse:
        """
        Decrease Order

         Endpoint for decreasing the number of contracts in an existing order. This is the only kind of edit available on order quantity. Cancelling an order is equivalent to decreasing an order amount to zero.

        POST /portfolio/orders/{order_id}/decrease

        Args:
            reduce_by: Number of contracts to decrease the order's count by. One of reduce_by or reduce_to must be provided.
            reduce_to: Number of contracts to decrease the order to. If the orders remaining count is lower, it does nothing. One of reduce_by or reduce_to must be provided.
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.decrease.create(order_id="string")
        ```
        """
        _json = to_encodable(
            item={"reduce_by": reduce_by, "reduce_to": reduce_to},
            dump_with=params._SerializerPortfolioOrdersDecreaseCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/portfolio/orders/{order_id}/decrease",
            json=_json,
            cast_to=models.PortfolioOrdersDecreaseCreateResponse,
            request_options=request_options or default_request_options(),
        )
