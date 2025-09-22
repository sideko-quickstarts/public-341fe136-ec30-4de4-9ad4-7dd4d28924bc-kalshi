import pydantic
import typing


class PortfolioPositionsListResponseMarketPositionsItem(pydantic.BaseModel):
    """
    PortfolioPositionsListResponseMarketPositionsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    fees_paid: typing.Optional[int] = pydantic.Field(alias="fees_paid", default=None)
    fees_paid_dollars: typing.Optional[str] = pydantic.Field(
        alias="fees_paid_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    last_updated_ts: typing.Optional[str] = pydantic.Field(
        alias="last_updated_ts", default=None
    )
    """
    Last time the position is updated.
    """
    market_exposure: typing.Optional[int] = pydantic.Field(
        alias="market_exposure", default=None
    )
    market_exposure_dollars: typing.Optional[str] = pydantic.Field(
        alias="market_exposure_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    position: typing.Optional[int] = pydantic.Field(alias="position", default=None)
    """
    Number of contracts bought in this market. Negative means NO contracts and positive means YES contracts.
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
    resting_orders_count: typing.Optional[int] = pydantic.Field(
        alias="resting_orders_count", default=None
    )
    """
    Aggregate size of resting orders in contract units.
    """
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    """
    Unique identifier for the market.
    """
    total_traded: typing.Optional[int] = pydantic.Field(
        alias="total_traded", default=None
    )
    total_traded_dollars: typing.Optional[str] = pydantic.Field(
        alias="total_traded_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
