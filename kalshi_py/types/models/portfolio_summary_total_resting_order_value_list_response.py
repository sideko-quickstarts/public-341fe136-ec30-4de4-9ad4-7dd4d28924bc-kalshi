import pydantic
import typing


class PortfolioSummaryTotalRestingOrderValueListResponse(pydantic.BaseModel):
    """
    PortfolioSummaryTotalRestingOrderValueListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    total_value: typing.Optional[int] = pydantic.Field(
        alias="total_value", default=None
    )
