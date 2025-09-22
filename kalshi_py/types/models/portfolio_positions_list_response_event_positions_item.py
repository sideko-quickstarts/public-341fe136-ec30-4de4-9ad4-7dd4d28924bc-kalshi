import pydantic
import typing


class PortfolioPositionsListResponseEventPositionsItem(pydantic.BaseModel):
    """
    PortfolioPositionsListResponseEventPositionsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    event_exposure: typing.Optional[int] = pydantic.Field(
        alias="event_exposure", default=None
    )
    event_exposure_dollars: typing.Optional[str] = pydantic.Field(
        alias="event_exposure_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    event_ticker: typing.Optional[str] = pydantic.Field(
        alias="event_ticker", default=None
    )
    """
    Unique identifier for events.
    """
    fees_paid: typing.Optional[int] = pydantic.Field(alias="fees_paid", default=None)
    fees_paid_dollars: typing.Optional[str] = pydantic.Field(
        alias="fees_paid_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    realized_pnl: typing.Optional[int] = pydantic.Field(
        alias="realized_pnl", default=None
    )
    realized_pnl_dollars: typing.Optional[str] = pydantic.Field(
        alias="realized_pnl_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    resting_order_count: typing.Optional[int] = pydantic.Field(
        alias="resting_order_count", default=None
    )
    """
    Aggregate size of resting orders in contract units.
    """
    total_cost: typing.Optional[int] = pydantic.Field(alias="total_cost", default=None)
    total_cost_dollars: typing.Optional[str] = pydantic.Field(
        alias="total_cost_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
