import pydantic
import typing

from .events_list_response_events_item_markets_item import (
    EventsListResponseEventsItemMarketsItem,
)


class EventsListResponseEventsItem(pydantic.BaseModel):
    """
    EventsListResponseEventsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    available_on_brokers: typing.Optional[bool] = pydantic.Field(
        alias="available_on_brokers", default=None
    )
    """
    Whether this event is available to trade on brokers.
    """
    category: typing.Optional[str] = pydantic.Field(alias="category", default=None)
    """
    Event category (deprecated, use series-level category instead).
    """
    collateral_return_type: typing.Optional[str] = pydantic.Field(
        alias="collateral_return_type", default=None
    )
    event_ticker: typing.Optional[str] = pydantic.Field(
        alias="event_ticker", default=None
    )
    """
    Unique identifier for this event.
    """
    markets: typing.Optional[typing.List[EventsListResponseEventsItemMarketsItem]] = (
        pydantic.Field(alias="markets", default=None)
    )
    """
    Array of markets associated with this event. Only populated when 'with_nested_markets=true' is specified in the request.
    """
    mutually_exclusive: typing.Optional[bool] = pydantic.Field(
        alias="mutually_exclusive", default=None
    )
    """
    If true, only one market in this event can resolve to 'yes'. If false, multiple markets can resolve to 'yes'.
    """
    price_level_structure: typing.Optional[str] = pydantic.Field(
        alias="price_level_structure", default=None
    )
    series_ticker: typing.Optional[str] = pydantic.Field(
        alias="series_ticker", default=None
    )
    """
    Unique identifier for the series this event belongs to.
    """
    strike_date: typing.Optional[typing.Any] = pydantic.Field(
        alias="strike_date", default=None
    )
    strike_period: typing.Optional[str] = pydantic.Field(
        alias="strike_period", default=None
    )
    """
    The time period this event covers (e.g., 'week', 'month'). Only filled when the event uses a period strike (mutually exclusive with strike_date).
    """
    sub_title: typing.Optional[str] = pydantic.Field(alias="sub_title", default=None)
    """
    Shortened descriptive title for the event.
    """
    title: typing.Optional[str] = pydantic.Field(alias="title", default=None)
    """
    Full title of the event.
    """
