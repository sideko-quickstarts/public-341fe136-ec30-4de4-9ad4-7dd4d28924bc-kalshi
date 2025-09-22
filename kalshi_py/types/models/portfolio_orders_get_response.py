import pydantic
import typing

from .portfolio_orders_get_response_order import PortfolioOrdersGetResponseOrder


class PortfolioOrdersGetResponse(pydantic.BaseModel):
    """
    PortfolioOrdersGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    order: typing.Optional[PortfolioOrdersGetResponseOrder] = pydantic.Field(
        alias="order", default=None
    )
