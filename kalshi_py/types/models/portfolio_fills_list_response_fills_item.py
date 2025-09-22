import pydantic
import typing


class PortfolioFillsListResponseFillsItem(pydantic.BaseModel):
    """
    PortfolioFillsListResponseFillsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    action: typing.Optional[str] = pydantic.Field(alias="action", default=None)
    count: typing.Optional[int] = pydantic.Field(alias="count", default=None)
    """
    Number of contracts bought or sold in this fill.
    """
    created_time: typing.Optional[typing.Any] = pydantic.Field(
        alias="created_time", default=None
    )
    is_taker: typing.Optional[bool] = pydantic.Field(alias="is_taker", default=None)
    """
    If true, this fill was a taker (removed liquidity from the order book).
    """
    no_price: typing.Optional[int] = pydantic.Field(alias="no_price", default=None)
    no_price_fixed: typing.Optional[str] = pydantic.Field(
        alias="no_price_fixed", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    order_id: typing.Optional[str] = pydantic.Field(alias="order_id", default=None)
    side: typing.Optional[str] = pydantic.Field(alias="side", default=None)
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    """
    Unique identifier for the market.
    """
    trade_id: typing.Optional[str] = pydantic.Field(alias="trade_id", default=None)
    yes_price: typing.Optional[int] = pydantic.Field(alias="yes_price", default=None)
    yes_price_fixed: typing.Optional[str] = pydantic.Field(
        alias="yes_price_fixed", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
