import pydantic
import typing

from .series_markets_candlesticks_list_response_candlesticks_item import (
    SeriesMarketsCandlesticksListResponseCandlesticksItem,
)


class SeriesMarketsCandlesticksListResponse(pydantic.BaseModel):
    """
    SeriesMarketsCandlesticksListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    candlesticks: typing.Optional[
        typing.List[SeriesMarketsCandlesticksListResponseCandlesticksItem]
    ] = pydantic.Field(alias="candlesticks", default=None)
    """
    Array of candlestick data points for the specified time range.
    """
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    """
    Unique identifier for the market.
    """
