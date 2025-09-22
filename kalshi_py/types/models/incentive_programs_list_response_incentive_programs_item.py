import pydantic
import typing


class IncentiveProgramsListResponseIncentiveProgramsItem(pydantic.BaseModel):
    """
    IncentiveProgramsListResponseIncentiveProgramsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    end_date: typing.Optional[str] = pydantic.Field(alias="end_date", default=None)
    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    incentive_type: typing.Optional[str] = pydantic.Field(
        alias="incentive_type", default=None
    )
    market_ticker: typing.Optional[str] = pydantic.Field(
        alias="market_ticker", default=None
    )
    paid_out: typing.Optional[bool] = pydantic.Field(alias="paid_out", default=None)
    period_reward: typing.Optional[int] = pydantic.Field(
        alias="period_reward", default=None
    )
    start_date: typing.Optional[str] = pydantic.Field(alias="start_date", default=None)
