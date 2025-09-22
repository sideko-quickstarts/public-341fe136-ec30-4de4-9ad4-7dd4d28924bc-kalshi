import pydantic
import typing


class PortfolioOrdersBatchedDeleteResponseOrdersItemOrder(pydantic.BaseModel):
    """
    PortfolioOrdersBatchedDeleteResponseOrdersItemOrder
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    action: typing.Optional[str] = pydantic.Field(alias="action", default=None)
    client_order_id: typing.Optional[str] = pydantic.Field(
        alias="client_order_id", default=None
    )
    created_time: typing.Optional[typing.Any] = pydantic.Field(
        alias="created_time", default=None
    )
    expiration_time: typing.Optional[typing.Any] = pydantic.Field(
        alias="expiration_time", default=None
    )
    fill_count: typing.Optional[int] = pydantic.Field(alias="fill_count", default=None)
    """
    The size of filled orders (maker + taker).
    """
    initial_count: typing.Optional[int] = pydantic.Field(
        alias="initial_count", default=None
    )
    """
    The initial size of the order (contract units).
    """
    last_update_time: typing.Optional[typing.Any] = pydantic.Field(
        alias="last_update_time", default=None
    )
    maker_fees: typing.Optional[int] = pydantic.Field(alias="maker_fees", default=None)
    maker_fill_cost: typing.Optional[int] = pydantic.Field(
        alias="maker_fill_cost", default=None
    )
    no_price: typing.Optional[int] = pydantic.Field(alias="no_price", default=None)
    no_price_dollars: typing.Optional[str] = pydantic.Field(
        alias="no_price_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    order_group_id: typing.Optional[str] = pydantic.Field(
        alias="order_group_id", default=None
    )
    order_id: typing.Optional[str] = pydantic.Field(alias="order_id", default=None)
    """
    Unique identifier for orders.
    """
    queue_position: typing.Optional[int] = pydantic.Field(
        alias="queue_position", default=None
    )
    """
    Position in the priority queue at a given price level.
    """
    remaining_count: typing.Optional[int] = pydantic.Field(
        alias="remaining_count", default=None
    )
    """
    The size of the remaining resting orders (contract units).
    """
    self_trade_prevention_type: typing.Optional[str] = pydantic.Field(
        alias="self_trade_prevention_type", default=None
    )
    side: typing.Optional[str] = pydantic.Field(alias="side", default=None)
    status: typing.Optional[str] = pydantic.Field(alias="status", default=None)
    taker_fees: typing.Optional[int] = pydantic.Field(alias="taker_fees", default=None)
    taker_fill_cost: typing.Optional[int] = pydantic.Field(
        alias="taker_fill_cost", default=None
    )
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    """
    Unique identifier for markets.
    """
    type_: typing.Optional[str] = pydantic.Field(alias="type", default=None)
    user_id: typing.Optional[str] = pydantic.Field(alias="user_id", default=None)
    """
    Unique identifier for users.
    """
    yes_price: typing.Optional[int] = pydantic.Field(alias="yes_price", default=None)
    yes_price_dollars: typing.Optional[str] = pydantic.Field(
        alias="yes_price_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
