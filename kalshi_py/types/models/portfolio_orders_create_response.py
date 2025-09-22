import pydantic
import typing

from .portfolio_orders_create_response_order import PortfolioOrdersCreateResponseOrder


class PortfolioOrdersCreateResponse(pydantic.BaseModel):
    """
    PortfolioOrdersCreateResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    order: typing.Optional[PortfolioOrdersCreateResponseOrder] = pydantic.Field(
        alias="order", default=None
    )
