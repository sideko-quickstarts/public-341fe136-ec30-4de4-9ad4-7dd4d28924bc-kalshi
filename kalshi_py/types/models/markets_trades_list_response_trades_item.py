import pydantic
import typing


class MarketsTradesListResponseTradesItem(pydantic.BaseModel):
    """
    MarketsTradesListResponseTradesItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    count: typing.Optional[int] = pydantic.Field(alias="count", default=None)
    """
    Number of contracts bought or sold in this trade.
    """
    created_time: typing.Optional[typing.Any] = pydantic.Field(
        alias="created_time", default=None
    )
    no_price: typing.Optional[int] = pydantic.Field(alias="no_price", default=None)
    taker_side: typing.Optional[str] = pydantic.Field(alias="taker_side", default=None)
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    """
    Unique identifier for the market.
    """
    trade_id: typing.Optional[str] = pydantic.Field(alias="trade_id", default=None)
    yes_price: typing.Optional[int] = pydantic.Field(alias="yes_price", default=None)
