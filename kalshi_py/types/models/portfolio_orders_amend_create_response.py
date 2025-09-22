import pydantic
import typing

from .portfolio_orders_amend_create_response_old_order import (
    PortfolioOrdersAmendCreateResponseOldOrder,
)
from .portfolio_orders_amend_create_response_order import (
    PortfolioOrdersAmendCreateResponseOrder,
)


class PortfolioOrdersAmendCreateResponse(pydantic.BaseModel):
    """
    PortfolioOrdersAmendCreateResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    old_order: typing.Optional[PortfolioOrdersAmendCreateResponseOldOrder] = (
        pydantic.Field(alias="old_order", default=None)
    )
    order: typing.Optional[PortfolioOrdersAmendCreateResponseOrder] = pydantic.Field(
        alias="order", default=None
    )
