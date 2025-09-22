import typing
import typing_extensions

from kalshi_py.types import models, params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


class AmendClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def create(
        self,
        *,
        order_id: str,
        action: typing.Union[
            typing.Optional[typing_extensions.Literal["buy", "sell"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        client_order_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        count: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        no_price: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        no_price_dollars: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        side: typing.Union[
            typing.Optional[typing_extensions.Literal["no", "yes"]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_client_order_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        yes_price: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        yes_price_dollars: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersAmendCreateResponse:
        """
        Amend Order

         Endpoint for amending the max number of fillable contracts and/or price in an existing order. Max fillable contracts is `remaining_count` + `fill_count`.

        POST /portfolio/orders/{order_id}/amend

        Args:
            action: Specifies if this is a buy or sell order. Cannot be amended and is validated against original order.
            client_order_id: str
            count: New total number of contracts for the order. This is the desired final count, not a delta.
            no_price: int
            no_price_dollars: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            side: Side of the order (yes or no). Cannot be amended and is validated against original order.
            ticker: Market ticker. Cannot be amended and is validated against original order.
            updated_client_order_id: str
            yes_price: int
            yes_price_dollars: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.portfolio.orders.amend.create(
            order_id="string", no_price_dollars="0.2300", yes_price_dollars="0.2300"
        )
        ```
        """
        _json = to_encodable(
            item={
                "action": action,
                "client_order_id": client_order_id,
                "count": count,
                "no_price": no_price,
                "no_price_dollars": no_price_dollars,
                "side": side,
                "ticker": ticker,
                "updated_client_order_id": updated_client_order_id,
                "yes_price": yes_price,
                "yes_price_dollars": yes_price_dollars,
            },
            dump_with=params._SerializerPortfolioOrdersAmendCreateBody,
        )
        return self._base_client.request(
            method="POST",
            path=f"/portfolio/orders/{order_id}/amend",
            json=_json,
            cast_to=models.PortfolioOrdersAmendCreateResponse,
            request_options=request_options or default_request_options(),
        )


class AsyncAmendClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def create(
        self,
        *,
        order_id: str,
        action: typing.Union[
            typing.Optional[typing_extensions.Literal["buy", "sell"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        client_order_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        count: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        no_price: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        no_price_dollars: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        side: typing.Union[
            typing.Optional[typing_extensions.Literal["no", "yes"]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ticker: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_client_order_id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        yes_price: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        yes_price_dollars: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> models.PortfolioOrdersAmendCreateResponse:
        """
        Amend Order

         Endpoint for amending the max number of fillable contracts and/or price in an existing order. Max fillable contracts is `remaining_count` + `fill_count`.

        POST /portfolio/orders/{order_id}/amend

        Args:
            action: Specifies if this is a buy or sell order. Cannot be amended and is validated against original order.
            client_order_id: str
            count: New total number of contracts for the order. This is the desired final count, not a delta.
            no_price: int
            no_price_dollars: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            side: Side of the order (yes or no). Cannot be amended and is validated against original order.
            ticker: Market ticker. Cannot be amended and is validated against original order.
            updated_client_order_id: str
            yes_price: int
            yes_price_dollars: Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
            order_id: Order ID
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.portfolio.orders.amend.create(
            order_id="string", no_price_dollars="0.2300", yes_price_dollars="0.2300"
        )
        ```
        """
        _json = to_encodable(
            item={
                "action": action,
                "client_order_id": client_order_id,
                "count": count,
                "no_price": no_price,
                "no_price_dollars": no_price_dollars,
                "side": side,
                "ticker": ticker,
                "updated_client_order_id": updated_client_order_id,
                "yes_price": yes_price,
                "yes_price_dollars": yes_price_dollars,
            },
            dump_with=params._SerializerPortfolioOrdersAmendCreateBody,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/portfolio/orders/{order_id}/amend",
            json=_json,
            cast_to=models.PortfolioOrdersAmendCreateResponse,
            request_options=request_options or default_request_options(),
        )
