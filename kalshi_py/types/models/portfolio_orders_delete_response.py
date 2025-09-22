import pydantic
import typing

from .portfolio_orders_delete_response_order import PortfolioOrdersDeleteResponseOrder


class PortfolioOrdersDeleteResponse(pydantic.BaseModel):
    """
    PortfolioOrdersDeleteResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    order: typing.Optional[PortfolioOrdersDeleteResponseOrder] = pydantic.Field(
        alias="order", default=None
    )
    reduced_by: typing.Optional[int] = pydantic.Field(alias="reduced_by", default=None)
    """
    How much the count of the order was reduced by because of this operation.
    """
