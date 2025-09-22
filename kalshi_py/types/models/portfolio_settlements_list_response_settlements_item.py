import pydantic
import typing
import typing_extensions


class PortfolioSettlementsListResponseSettlementsItem(pydantic.BaseModel):
    """
    PortfolioSettlementsListResponseSettlementsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    market_result: typing.Optional[
        typing_extensions.Literal["no", "scalar", "void", "yes"]
    ] = pydantic.Field(alias="market_result", default=None)
    """
    The outcome of the market settlement. 'yes' = market resolved to YES, 'no' = market resolved to NO, 'scalar' = scalar market settled at a specific value, 'void' = market was voided/cancelled and all positions returned at original cost.
    """
    no_count: typing.Optional[int] = pydantic.Field(alias="no_count", default=None)
    """
    Number of NO contracts owned at the time of settlement.
    """
    no_total_cost: typing.Optional[int] = pydantic.Field(
        alias="no_total_cost", default=None
    )
    revenue: typing.Optional[int] = pydantic.Field(alias="revenue", default=None)
    settled_time: typing.Optional[typing.Any] = pydantic.Field(
        alias="settled_time", default=None
    )
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    """
    The ticker symbol of the market that was settled.
    """
    value: typing.Optional[int] = pydantic.Field(alias="value", default=None)
    yes_count: typing.Optional[int] = pydantic.Field(alias="yes_count", default=None)
    """
    Number of YES contracts owned at the time of settlement.
    """
    yes_total_cost: typing.Optional[int] = pydantic.Field(
        alias="yes_total_cost", default=None
    )
