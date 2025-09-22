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


class BatchedClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def delete(
        self,
        *,
        ids: typing.Union[
            typing.Optional[typing.List[str]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersBatchedDeleteResponse:
        """
        Batch Cancel Orders

         Endpoint for cancelling up to 20 orders at once. Available to members with advanced access only.

        DELETE /portfolio/orders/batched

        Args:
            ids: An array of order IDs to cancel.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.batched.delete()
        ```
        """
        _json = to_encodable(
            item={"ids": ids},
            dump_with=params._SerializerPortfolioOrdersBatchedDeleteBody,
        )
        return self._base_client.request(
            method="DELETE",
            path="/portfolio/orders/batched",
            json=_json,
            cast_to=models.PortfolioOrdersBatchedDeleteResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        orders: typing.Union[
            typing.Optional[
                typing.List[params.PortfolioOrdersBatchedCreateBodyOrdersItem]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersBatchedCreateResponse:
        """
        Batch Create Orders

         Endpoint for submitting a batch of orders. Each order in the batch is counted against the total rate limit for order operations. Consequently, the size of the batch is capped by the current per-second rate-limit configuration applicable to the user. At the moment of writing, the limit is 20 orders per batch. Available to members with advanced access only.

        POST /portfolio/orders/batched

        Args:
            orders: An array of individual orders to place.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.batched.create()
        ```
        """
        _json = to_encodable(
            item={"orders": orders},
            dump_with=params._SerializerPortfolioOrdersBatchedCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/portfolio/orders/batched",
            json=_json,
            cast_to=models.PortfolioOrdersBatchedCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncBatchedClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def delete(
        self,
        *,
        ids: typing.Union[
            typing.Optional[typing.List[str]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersBatchedDeleteResponse:
        """
        Batch Cancel Orders

         Endpoint for cancelling up to 20 orders at once. Available to members with advanced access only.

        DELETE /portfolio/orders/batched

        Args:
            ids: An array of order IDs to cancel.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.batched.delete()
        ```
        """
        _json = to_encodable(
            item={"ids": ids},
            dump_with=params._SerializerPortfolioOrdersBatchedDeleteBody,
        )
        return await self._base_client.request(
            method="DELETE",
            path="/portfolio/orders/batched",
            json=_json,
            cast_to=models.PortfolioOrdersBatchedDeleteResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        orders: typing.Union[
            typing.Optional[
                typing.List[params.PortfolioOrdersBatchedCreateBodyOrdersItem]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersBatchedCreateResponse:
        """
        Batch Create Orders

         Endpoint for submitting a batch of orders. Each order in the batch is counted against the total rate limit for order operations. Consequently, the size of the batch is capped by the current per-second rate-limit configuration applicable to the user. At the moment of writing, the limit is 20 orders per batch. Available to members with advanced access only.

        POST /portfolio/orders/batched

        Args:
            orders: An array of individual orders to place.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.batched.create()
        ```
        """
        _json = to_encodable(
            item={"orders": orders},
            dump_with=params._SerializerPortfolioOrdersBatchedCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/portfolio/orders/batched",
            json=_json,
            cast_to=models.PortfolioOrdersBatchedCreateResponse,
            request_options=request_options or default_request_options(),
        )
