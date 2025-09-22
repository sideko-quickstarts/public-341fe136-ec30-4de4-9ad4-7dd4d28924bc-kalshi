import pydantic
import typing

from .events_candlesticks_list_response_market_candlesticks_item_item_price import (
    EventsCandlesticksListResponseMarketCandlesticksItemItemPrice,
)
from .events_candlesticks_list_response_market_candlesticks_item_item_yes_ask import (
    EventsCandlesticksListResponseMarketCandlesticksItemItemYesAsk,
)
from .events_candlesticks_list_response_market_candlesticks_item_item_yes_bid import (
    EventsCandlesticksListResponseMarketCandlesticksItemItemYesBid,
)


class EventsCandlesticksListResponseMarketCandlesticksItemItem(pydantic.BaseModel):
    """
    EventsCandlesticksListResponseMarketCandlesticksItemItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    end_period_ts: typing.Optional[int] = pydantic.Field(
        alias="end_period_ts", default=None
    )
    """
    Unix timestamp for the inclusive end of the candlestick period.
    """
    open_interest: typing.Optional[int] = pydantic.Field(
        alias="open_interest", default=None
    )
    """
    Number of contracts bought on the market by end of the candlestick period (end_period_ts).
    """
    price: typing.Optional[
        EventsCandlesticksListResponseMarketCandlesticksItemItemPrice
    ] = pydantic.Field(alias="price", default=None)
    volume: typing.Optional[int] = pydantic.Field(alias="volume", default=None)
    """
    Number of contracts bought on the market during the candlestick period.
    """
    yes_ask: typing.Optional[
        EventsCandlesticksListResponseMarketCandlesticksItemItemYesAsk
    ] = pydantic.Field(alias="yes_ask", default=None)
    yes_bid: typing.Optional[
        EventsCandlesticksListResponseMarketCandlesticksItemItemYesBid
    ] = pydantic.Field(alias="yes_bid", default=None)
