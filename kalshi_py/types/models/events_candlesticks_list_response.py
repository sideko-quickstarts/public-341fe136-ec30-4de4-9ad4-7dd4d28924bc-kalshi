import pydantic
import typing

from .events_candlesticks_list_response_market_candlesticks_item_item import (
    EventsCandlesticksListResponseMarketCandlesticksItemItem,
)


class EventsCandlesticksListResponse(pydantic.BaseModel):
    """
    EventsCandlesticksListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    adjusted_end_ts: typing.Optional[int] = pydantic.Field(
        alias="adjusted_end_ts", default=None
    )
    """
    Adjusted end timestamp if the requested candlesticks would be larger than maxAggregateCandidates.
    """
    market_candlesticks: typing.Optional[
        typing.List[
            typing.List[EventsCandlesticksListResponseMarketCandlesticksItemItem]
        ]
    ] = pydantic.Field(alias="market_candlesticks", default=None)
    """
    Array of market candlestick arrays, one for each market in the event.
    """
    market_tickers: typing.Optional[typing.List[str]] = pydantic.Field(
        alias="market_tickers", default=None
    )
    """
    Array of market tickers in the event.
    """
