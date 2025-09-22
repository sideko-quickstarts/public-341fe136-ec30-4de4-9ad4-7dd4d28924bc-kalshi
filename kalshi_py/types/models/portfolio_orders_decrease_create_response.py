import pydantic
import typing

from .portfolio_orders_decrease_create_response_order import (
    PortfolioOrdersDecreaseCreateResponseOrder,
)


class PortfolioOrdersDecreaseCreateResponse(pydantic.BaseModel):
    """
    PortfolioOrdersDecreaseCreateResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    order: typing.Optional[PortfolioOrdersDecreaseCreateResponseOrder] = pydantic.Field(
        alias="order", default=None
    )
