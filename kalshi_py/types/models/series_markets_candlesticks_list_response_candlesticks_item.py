import pydantic
import typing

from .series_markets_candlesticks_list_response_candlesticks_item_price import (
    SeriesMarketsCandlesticksListResponseCandlesticksItemPrice,
)
from .series_markets_candlesticks_list_response_candlesticks_item_yes_ask import (
    SeriesMarketsCandlesticksListResponseCandlesticksItemYesAsk,
)
from .series_markets_candlesticks_list_response_candlesticks_item_yes_bid import (
    SeriesMarketsCandlesticksListResponseCandlesticksItemYesBid,
)


class SeriesMarketsCandlesticksListResponseCandlesticksItem(pydantic.BaseModel):
    """
    SeriesMarketsCandlesticksListResponseCandlesticksItem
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
        SeriesMarketsCandlesticksListResponseCandlesticksItemPrice
    ] = pydantic.Field(alias="price", default=None)
    volume: typing.Optional[int] = pydantic.Field(alias="volume", default=None)
    """
    Number of contracts bought on the market during the candlestick period.
    """
    yes_ask: typing.Optional[
        SeriesMarketsCandlesticksListResponseCandlesticksItemYesAsk
    ] = pydantic.Field(alias="yes_ask", default=None)
    yes_bid: typing.Optional[
        SeriesMarketsCandlesticksListResponseCandlesticksItemYesBid
    ] = pydantic.Field(alias="yes_bid", default=None)
