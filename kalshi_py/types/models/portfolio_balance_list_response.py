import pydantic
import typing


class PortfolioBalanceListResponse(pydantic.BaseModel):
    """
    PortfolioBalanceListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    balance: typing.Optional[int] = pydantic.Field(alias="balance", default=None)
    updated_ts: typing.Optional[int] = pydantic.Field(alias="updated_ts", default=None)
    """
    Timestamp of the last update to the balance.
    """
