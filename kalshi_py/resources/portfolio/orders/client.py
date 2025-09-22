import typing
import typing_extensions

from kalshi_py.resources.portfolio.orders.amend import AmendClient, AsyncAmendClient
from kalshi_py.resources.portfolio.orders.batched import (
    AsyncBatchedClient,
    BatchedClient,
)
from kalshi_py.resources.portfolio.orders.decrease import (
    AsyncDecreaseClient,
    DecreaseClient,
)
from kalshi_py.resources.portfolio.orders.queue_position import (
    AsyncQueuePositionClient,
    QueuePositionClient,
)
from kalshi_py.resources.portfolio.orders.queue_positions import (
    AsyncQueuePositionsClient,
    QueuePositionsClient,
)
from kalshi_py.types import models, params
from make_api_request import (
    AsyncBaseClient,
    QueryParams,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    encode_query_param,
    to_encodable,
    type_utils,
)


class OrdersClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.batched = BatchedClient(base_client=self._base_client)
        self.queue_positions = QueuePositionsClient(base_client=self._base_client)
        self.queue_position = QueuePositionClient(base_client=self._base_client)
        self.amend = AmendClient(base_client=self._base_client)
        self.decrease = DecreaseClient(base_client=self._base_client)

    def delete(
        self, *, order_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioOrdersDeleteResponse:
        """
        Cancel Order

         Endpoint for canceling orders. The value for the orderId should match the id field of the order you want to decrease. Commonly, DELETE-type endpoints return 204 status with no body content on success. But we can't completely delete the order, as it may be partially filled already. Instead, the DeleteOrder endpoint reduce the order completely, essentially zeroing the remaining resting contracts on it. The zeroed order is returned on the response payload as a form of validation for the client.

        DELETE /portfolio/orders/{order_id}

        Args:
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.delete(order_id="string")
        ```
        """
        return self._base_client.request(
            method="DELETE",
            path=f"/portfolio/orders/{order_id}",
            cast_to=models.PortfolioOrdersDeleteResponse,
            request_options=request_options or default_request_options(),
        )

    def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        max_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        status: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersListResponse:
        """
        Get Orders

         Endpoint for getting all orders for the member.

        GET /portfolio/orders

        Args:
            cursor: The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page.
            event_ticker: Restricts the response to orders in a single event.
            limit: Parameter to specify the number of results per page. Defaults to 100.
            max_ts: Restricts the response to orders before a timestamp, formatted as a Unix Timestamp.
            min_ts: Restricts the response to orders after a timestamp, formatted as a Unix Timestamp.
            status: Restricts the response to orders that have a certain status: resting, canceled, or executed.
            ticker: Restricts the response to orders in a single market.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(cursor, type_utils.NotGiven):
            encode_query_param(
                _query,
                "cursor",
                to_encodable(item=cursor, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "event_ticker",
                to_encodable(item=event_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(max_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "max_ts",
                to_encodable(item=max_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(min_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_ts",
                to_encodable(item=min_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(status, type_utils.NotGiven):
            encode_query_param(
                _query,
                "status",
                to_encodable(item=status, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ticker",
                to_encodable(item=ticker, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/portfolio/orders",
            query_params=_query,
            cast_to=models.PortfolioOrdersListResponse,
            request_options=request_options or default_request_options(),
        )

    def get(
        self, *, order_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioOrdersGetResponse:
        """
        Get Order

         Endpoint for getting a single order.

        GET /portfolio/orders/{order_id}

        Args:
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.get(order_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/portfolio/orders/{order_id}",
            cast_to=models.PortfolioOrdersGetResponse,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        action: typing.Union[
            typing.Optional[typing_extensions.Literal["buy", "sell"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        buy_max_cost: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        client_order_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        count: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        expiration_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        no_price: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        no_price_dollars: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        order_group_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        post_only: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        self_trade_prevention_type: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sell_position_capped: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sell_position_floor: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        side: typing.Union[
            typing.Optional[typing_extensions.Literal["no", "yes"]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        time_in_force: typing.Union[
            typing.Optional[
                typing_extensions.Literal["fill_or_kill", "immediate_or_cancel"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        type_: typing.Union[
            typing.Optional[typing_extensions.Literal["limit", "market"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        yes_price: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        yes_price_dollars: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersCreateResponse:
        """
        Create Order

         Endpoint for submitting orders in a market.

        POST /portfolio/orders

        Args:
            action: Specifies if this is a buy or sell order.
            buy_max_cost: int
            client_order_id: str
            count: Number of contracts to be bought or sold.
            expiration_ts: Expiration time of the order, in unix seconds. If not supplied, the order won't expire until explicitly cancelled (GTC). If the time is in the past, the order will attempt to fill and cancel any remainder (IOC). If the time is in the future, the unfilled quantity will expire at the specified time.
            no_price: int
            no_price_dollars: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            order_group_id: str
            post_only: If this flag is set to true, an order will be rejected if it crosses the spread and executes.
            self_trade_prevention_type: str
            sell_position_capped: SellPositionCapped prevents sell orders from exceeding your current position. This option can only be used with Immediate-or-Cancel (IoC) orders.
            sell_position_floor: SellPositionFloor will not let you flip position for a market order if set to 0. Deprecated: Use sell_position_capped instead.
            side: Specifies if this is a 'yes' or 'no' order.
            ticker: The ticker of the market the order will be placed in.
            time_in_force: Currently only 'fill_or_kill' and 'immediate_or_cancel' are supported. When not specified, defaults to GTC (Good Till Canceled) if no expiration_ts is provided, or GTT (Good Till Time) if expiration_ts is provided.
            type: Specifies if this is a 'market' or a 'limit' order. Note that either the Yes Price or the No Price must be provided for limit orders.
            yes_price: int
            yes_price_dollars: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.create(
            no_price_dollars="0.2300", yes_price_dollars="0.2300"
        )
        ```
        """
        _json = to_encodable(
            item={
                "action": action,
                "buy_max_cost": buy_max_cost,
                "client_order_id": client_order_id,
                "count": count,
                "expiration_ts": expiration_ts,
                "no_price": no_price,
                "no_price_dollars": no_price_dollars,
                "order_group_id": order_group_id,
                "post_only": post_only,
                "self_trade_prevention_type": self_trade_prevention_type,
                "sell_position_capped": sell_position_capped,
                "sell_position_floor": sell_position_floor,
                "side": side,
                "ticker": ticker,
                "time_in_force": time_in_force,
                "type_": type_,
                "yes_price": yes_price,
                "yes_price_dollars": yes_price_dollars,
            },
            dump_with=params._SerializerPortfolioOrdersCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path="/portfolio/orders",
            json=_json,
            cast_to=models.PortfolioOrdersCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncOrdersClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.batched = AsyncBatchedClient(base_client=self._base_client)
        self.queue_positions = AsyncQueuePositionsClient(base_client=self._base_client)
        self.queue_position = AsyncQueuePositionClient(base_client=self._base_client)
        self.amend = AsyncAmendClient(base_client=self._base_client)
        self.decrease = AsyncDecreaseClient(base_client=self._base_client)

    async def delete(
        self, *, order_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioOrdersDeleteResponse:
        """
        Cancel Order

         Endpoint for canceling orders. The value for the orderId should match the id field of the order you want to decrease. Commonly, DELETE-type endpoints return 204 status with no body content on success. But we can't completely delete the order, as it may be partially filled already. Instead, the DeleteOrder endpoint reduce the order completely, essentially zeroing the remaining resting contracts on it. The zeroed order is returned on the response payload as a form of validation for the client.

        DELETE /portfolio/orders/{order_id}

        Args:
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.delete(order_id="string")
        ```
        """
        return await self._base_client.request(
            method="DELETE",
            path=f"/portfolio/orders/{order_id}",
            cast_to=models.PortfolioOrdersDeleteResponse,
            request_options=request_options or default_request_options(),
        )

    async def list(
        self,
        *,
        cursor: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        event_ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        max_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        min_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        status: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersListResponse:
        """
        Get Orders

         Endpoint for getting all orders for the member.

        GET /portfolio/orders

        Args:
            cursor: The Cursor represents a pointer to the next page of records in the pagination. Use the value returned from the previous response to get the next page.
            event_ticker: Restricts the response to orders in a single event.
            limit: Parameter to specify the number of results per page. Defaults to 100.
            max_ts: Restricts the response to orders before a timestamp, formatted as a Unix Timestamp.
            min_ts: Restricts the response to orders after a timestamp, formatted as a Unix Timestamp.
            status: Restricts the response to orders that have a certain status: resting, canceled, or executed.
            ticker: Restricts the response to orders in a single market.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(cursor, type_utils.NotGiven):
            encode_query_param(
                _query,
                "cursor",
                to_encodable(item=cursor, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(event_ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "event_ticker",
                to_encodable(item=event_ticker, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(max_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "max_ts",
                to_encodable(item=max_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(min_ts, type_utils.NotGiven):
            encode_query_param(
                _query,
                "min_ts",
                to_encodable(item=min_ts, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(status, type_utils.NotGiven):
            encode_query_param(
                _query,
                "status",
                to_encodable(item=status, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(ticker, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ticker",
                to_encodable(item=ticker, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/portfolio/orders",
            query_params=_query,
            cast_to=models.PortfolioOrdersListResponse,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self, *, order_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> models.PortfolioOrdersGetResponse:
        """
        Get Order

         Endpoint for getting a single order.

        GET /portfolio/orders/{order_id}

        Args:
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.get(order_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/portfolio/orders/{order_id}",
            cast_to=models.PortfolioOrdersGetResponse,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        action: typing.Union[
            typing.Optional[typing_extensions.Literal["buy", "sell"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        buy_max_cost: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        client_order_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        count: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        expiration_ts: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        no_price: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        no_price_dollars: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        order_group_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        post_only: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        self_trade_prevention_type: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sell_position_capped: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        sell_position_floor: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        side: typing.Union[
            typing.Optional[typing_extensions.Literal["no", "yes"]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        time_in_force: typing.Union[
            typing.Optional[
                typing_extensions.Literal["fill_or_kill", "immediate_or_cancel"]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        type_: typing.Union[
            typing.Optional[typing_extensions.Literal["limit", "market"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        yes_price: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        yes_price_dollars: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersCreateResponse:
        """
        Create Order

         Endpoint for submitting orders in a market.

        POST /portfolio/orders

        Args:
            action: Specifies if this is a buy or sell order.
            buy_max_cost: int
            client_order_id: str
            count: Number of contracts to be bought or sold.
            expiration_ts: Expiration time of the order, in unix seconds. If not supplied, the order won't expire until explicitly cancelled (GTC). If the time is in the past, the order will attempt to fill and cancel any remainder (IOC). If the time is in the future, the unfilled quantity will expire at the specified time.
            no_price: int
            no_price_dollars: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            order_group_id: str
            post_only: If this flag is set to true, an order will be rejected if it crosses the spread and executes.
            self_trade_prevention_type: str
            sell_position_capped: SellPositionCapped prevents sell orders from exceeding your current position. This option can only be used with Immediate-or-Cancel (IoC) orders.
            sell_position_floor: SellPositionFloor will not let you flip position for a market order if set to 0. Deprecated: Use sell_position_capped instead.
            side: Specifies if this is a 'yes' or 'no' order.
            ticker: The ticker of the market the order will be placed in.
            time_in_force: Currently only 'fill_or_kill' and 'immediate_or_cancel' are supported. When not specified, defaults to GTC (Good Till Canceled) if no expiration_ts is provided, or GTT (Good Till Time) if expiration_ts is provided.
            type: Specifies if this is a 'market' or a 'limit' order. Note that either the Yes Price or the No Price must be provided for limit orders.
            yes_price: int
            yes_price_dollars: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.create(
            no_price_dollars="0.2300", yes_price_dollars="0.2300"
        )
        ```
        """
        _json = to_encodable(
            item={
                "action": action,
                "buy_max_cost": buy_max_cost,
                "client_order_id": client_order_id,
                "count": count,
                "expiration_ts": expiration_ts,
                "no_price": no_price,
                "no_price_dollars": no_price_dollars,
                "order_group_id": order_group_id,
                "post_only": post_only,
                "self_trade_prevention_type": self_trade_prevention_type,
                "sell_position_capped": sell_position_capped,
                "sell_position_floor": sell_position_floor,
                "side": side,
                "ticker": ticker,
                "time_in_force": time_in_force,
                "type_": type_,
                "yes_price": yes_price,
                "yes_price_dollars": yes_price_dollars,
            },
            dump_with=params._SerializerPortfolioOrdersCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path="/portfolio/orders",
            json=_json,
            cast_to=models.PortfolioOrdersCreateResponse,
            request_options=request_options or default_request_options(),
        )
