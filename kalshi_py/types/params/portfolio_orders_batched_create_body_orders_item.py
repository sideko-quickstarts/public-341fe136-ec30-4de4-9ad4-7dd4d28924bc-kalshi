import pydantic
import typing
import typing_extensions


class PortfolioOrdersBatchedCreateBodyOrdersItem(typing_extensions.TypedDict):
    """
    PortfolioOrdersBatchedCreateBodyOrdersItem
    """

    action: typing_extensions.NotRequired[typing_extensions.Literal["buy", "sell"]]
    """
    Specifies if this is a buy or sell order.
    """

    buy_max_cost: typing_extensions.NotRequired[int]

    client_order_id: typing_extensions.NotRequired[str]

    count: typing_extensions.NotRequired[int]
    """
    Number of contracts to be bought or sold.
    """

    expiration_ts: typing_extensions.NotRequired[int]
    """
    Expiration time of the order, in unix seconds. If not supplied, the order won't expire until explicitly cancelled (GTC). If the time is in the past, the order will attempt to fill and cancel any remainder (IOC). If the time is in the future, the unfilled quantity will expire at the specified time.
    """

    no_price: typing_extensions.NotRequired[int]

    no_price_dollars: typing_extensions.NotRequired[str]
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """

    order_group_id: typing_extensions.NotRequired[str]

    post_only: typing_extensions.NotRequired[bool]
    """
    If this flag is set to true, an order will be rejected if it crosses the spread and executes.
    """

    self_trade_prevention_type: typing_extensions.NotRequired[str]

    sell_position_capped: typing_extensions.NotRequired[bool]
    """
    SellPositionCapped prevents sell orders from exceeding your current position. This option can only be used with Immediate-or-Cancel (IoC) orders.
    """

    sell_position_floor: typing_extensions.NotRequired[int]
    """
    SellPositionFloor will not let you flip position for a market order if set to 0. Deprecated: Use sell_position_capped instead.
    """

    side: typing_extensions.NotRequired[typing_extensions.Literal["no", "yes"]]
    """
    Specifies if this is a 'yes' or 'no' order.
    """

    ticker: typing_extensions.NotRequired[str]
    """
    The ticker of the market the order will be placed in.
    """

    time_in_force: typing_extensions.NotRequired[
        typing_extensions.Literal["fill_or_kill", "immediate_or_cancel"]
    ]
    """
    Currently only 'fill_or_kill' and 'immediate_or_cancel' are supported. When not specified, defaults to GTC (Good Till Canceled) if no expiration_ts is provided, or GTT (Good Till Time) if expiration_ts is provided.
    """

    type_: typing_extensions.NotRequired[typing_extensions.Literal["limit", "market"]]
    """
    Specifies if this is a 'market' or a 'limit' order. Note that either the Yes Price or the No Price must be provided for limit orders.
    """

    yes_price: typing_extensions.NotRequired[int]

    yes_price_dollars: typing_extensions.NotRequired[str]
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """


class _SerializerPortfolioOrdersBatchedCreateBodyOrdersItem(pydantic.BaseModel):
    """
    Serializer for PortfolioOrdersBatchedCreateBodyOrdersItem handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    action: typing.Optional[typing_extensions.Literal["buy", "sell"]] = pydantic.Field(
        alias="action", default=None
    )
    buy_max_cost: typing.Optional[int] = pydantic.Field(
        alias="buy_max_cost", default=None
    )
    client_order_id: typing.Optional[str] = pydantic.Field(
        alias="client_order_id", default=None
    )
    count: typing.Optional[int] = pydantic.Field(alias="count", default=None)
    expiration_ts: typing.Optional[int] = pydantic.Field(
        alias="expiration_ts", default=None
    )
    no_price: typing.Optional[int] = pydantic.Field(alias="no_price", default=None)
    no_price_dollars: typing.Optional[str] = pydantic.Field(
        alias="no_price_dollars", default=None
    )
    order_group_id: typing.Optional[str] = pydantic.Field(
        alias="order_group_id", default=None
    )
    post_only: typing.Optional[bool] = pydantic.Field(alias="post_only", default=None)
    self_trade_prevention_type: typing.Optional[str] = pydantic.Field(
        alias="self_trade_prevention_type", default=None
    )
    sell_position_capped: typing.Optional[bool] = pydantic.Field(
        alias="sell_position_capped", default=None
    )
    sell_position_floor: typing.Optional[int] = pydantic.Field(
        alias="sell_position_floor", default=None
    )
    side: typing.Optional[typing_extensions.Literal["no", "yes"]] = pydantic.Field(
        alias="side", default=None
    )
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    time_in_force: typing.Optional[
        typing_extensions.Literal["fill_or_kill", "immediate_or_cancel"]
    ] = pydantic.Field(alias="time_in_force", default=None)
    type_: typing.Optional[typing_extensions.Literal["limit", "market"]] = (
        pydantic.Field(alias="type", default=None)
    )
    yes_price: typing.Optional[int] = pydantic.Field(alias="yes_price", default=None)
    yes_price_dollars: typing.Optional[str] = pydantic.Field(
        alias="yes_price_dollars", default=None
    )
