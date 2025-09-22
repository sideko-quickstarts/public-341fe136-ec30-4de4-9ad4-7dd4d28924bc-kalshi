import pydantic
import typing


class EventsListResponseEventsItemMarketsItem(pydantic.BaseModel):
    """
    Contains information about a market
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    can_close_early: bool = pydantic.Field(
        alias="can_close_early",
    )
    """
    Whether market can close early
    """
    category: str = pydantic.Field(
        alias="category",
    )
    """
    Market category
    """
    close_time: str = pydantic.Field(
        alias="close_time",
    )
    """
    Time when trading ends
    """
    event_ticker: str = pydantic.Field(
        alias="event_ticker",
    )
    """
    Unique identifier for events
    """
    expiration_time: str = pydantic.Field(
        alias="expiration_time",
    )
    """
    Time when market expires
    """
    expiration_value: str = pydantic.Field(
        alias="expiration_value",
    )
    """
    Expiration value
    """
    last_price: int = pydantic.Field(
        alias="last_price",
    )
    """
    Last traded price
    """
    last_price_dollars: typing.Optional[str] = pydantic.Field(
        alias="last_price_dollars", default=None
    )
    """
    Last traded price in dollars
    """
    latest_expiration_time: str = pydantic.Field(
        alias="latest_expiration_time",
    )
    """
    Latest possible expiration time
    """
    liquidity: int = pydantic.Field(
        alias="liquidity",
    )
    """
    Current liquidity
    """
    liquidity_dollars: typing.Optional[str] = pydantic.Field(
        alias="liquidity_dollars", default=None
    )
    """
    Current liquidity in dollars
    """
    market_type: str = pydantic.Field(
        alias="market_type",
    )
    """
    Type of market (binary, scalar)
    """
    no_ask: int = pydantic.Field(
        alias="no_ask",
    )
    """
    Lowest NO sell offer price
    """
    no_ask_dollars: typing.Optional[str] = pydantic.Field(
        alias="no_ask_dollars", default=None
    )
    """
    Lowest NO sell offer price in dollars
    """
    no_bid: int = pydantic.Field(
        alias="no_bid",
    )
    """
    Highest NO buy offer price
    """
    no_bid_dollars: typing.Optional[str] = pydantic.Field(
        alias="no_bid_dollars", default=None
    )
    """
    Highest NO buy offer price in dollars
    """
    no_sub_title: str = pydantic.Field(
        alias="no_sub_title",
    )
    """
    Shortened title for the no side
    """
    notional_value: int = pydantic.Field(
        alias="notional_value",
    )
    """
    Notional value of contract
    """
    notional_value_dollars: typing.Optional[str] = pydantic.Field(
        alias="notional_value_dollars", default=None
    )
    """
    Notional value of contract in dollars
    """
    open_interest: int = pydantic.Field(
        alias="open_interest",
    )
    """
    Open interest
    """
    open_time: str = pydantic.Field(
        alias="open_time",
    )
    """
    Time when trading begins
    """
    previous_price: int = pydantic.Field(
        alias="previous_price",
    )
    """
    Previous traded price
    """
    previous_price_dollars: typing.Optional[str] = pydantic.Field(
        alias="previous_price_dollars", default=None
    )
    """
    Previous traded price in dollars
    """
    previous_yes_ask: int = pydantic.Field(
        alias="previous_yes_ask",
    )
    """
    Previous YES ask price
    """
    previous_yes_ask_dollars: typing.Optional[str] = pydantic.Field(
        alias="previous_yes_ask_dollars", default=None
    )
    """
    Previous YES ask price in dollars
    """
    previous_yes_bid: int = pydantic.Field(
        alias="previous_yes_bid",
    )
    """
    Previous YES bid price
    """
    previous_yes_bid_dollars: typing.Optional[str] = pydantic.Field(
        alias="previous_yes_bid_dollars", default=None
    )
    """
    Previous YES bid price in dollars
    """
    response_price_units: str = pydantic.Field(
        alias="response_price_units",
    )
    """
    Price units for response
    """
    result: str = pydantic.Field(
        alias="result",
    )
    """
    Settlement result
    """
    risk_limit_cents: int = pydantic.Field(
        alias="risk_limit_cents",
    )
    """
    Risk limit in cents
    """
    rules_primary: str = pydantic.Field(
        alias="rules_primary",
    )
    """
    Primary market rules
    """
    rules_secondary: str = pydantic.Field(
        alias="rules_secondary",
    )
    """
    Secondary market rules
    """
    settlement_timer_seconds: int = pydantic.Field(
        alias="settlement_timer_seconds",
    )
    """
    Settlement timer in seconds
    """
    settlement_value: typing.Optional[int] = pydantic.Field(
        alias="settlement_value", default=None
    )
    """
    The settlement value of the YES/LONG side of the contract. Only filled after determination.
    """
    settlement_value_dollars: typing.Optional[str] = pydantic.Field(
        alias="settlement_value_dollars", default=None
    )
    """
    The settlement value of the YES/LONG side of the contract. Only filled after determination.
    """
    status: str = pydantic.Field(
        alias="status",
    )
    """
    Current market status
    """
    subtitle: str = pydantic.Field(
        alias="subtitle",
    )
    """
    Shortened title for this market
    """
    tick_size: int = pydantic.Field(
        alias="tick_size",
    )
    """
    Minimum price movement
    """
    ticker: str = pydantic.Field(
        alias="ticker",
    )
    """
    Unique identifier for markets
    """
    title: typing.Optional[str] = pydantic.Field(alias="title", default=None)
    """
    Full title describing this market
    """
    volume: int = pydantic.Field(
        alias="volume",
    )
    """
    Trading volume
    """
    volume_24h: int = pydantic.Field(
        alias="volume_24h",
    )
    """
    24h trading volume
    """
    yes_ask: int = pydantic.Field(
        alias="yes_ask",
    )
    """
    Lowest YES sell offer price
    """
    yes_ask_dollars: typing.Optional[str] = pydantic.Field(
        alias="yes_ask_dollars", default=None
    )
    """
    Lowest YES sell offer price in dollars
    """
    yes_bid: int = pydantic.Field(
        alias="yes_bid",
    )
    """
    Highest YES buy offer price
    """
    yes_bid_dollars: typing.Optional[str] = pydantic.Field(
        alias="yes_bid_dollars", default=None
    )
    """
    Highest YES buy offer price in dollars
    """
    yes_sub_title: str = pydantic.Field(
        alias="yes_sub_title",
    )
    """
    Shortened title for the yes side
    """
