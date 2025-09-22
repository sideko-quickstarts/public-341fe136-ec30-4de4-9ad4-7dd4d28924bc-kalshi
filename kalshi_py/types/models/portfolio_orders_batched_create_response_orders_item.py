import pydantic
import typing

from .portfolio_orders_batched_create_response_orders_item_error import (
    PortfolioOrdersBatchedCreateResponseOrdersItemError,
)
from .portfolio_orders_batched_create_response_orders_item_order import (
    PortfolioOrdersBatchedCreateResponseOrdersItemOrder,
)


class PortfolioOrdersBatchedCreateResponseOrdersItem(pydantic.BaseModel):
    """
    PortfolioOrdersBatchedCreateResponseOrdersItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    client_order_id: typing.Optional[str] = pydantic.Field(
        alias="client_order_id", default=None
    )
    error: typing.Optional[PortfolioOrdersBatchedCreateResponseOrdersItemError] = (
        pydantic.Field(alias="error", default=None)
    )
    order: typing.Optional[PortfolioOrdersBatchedCreateResponseOrdersItemOrder] = (
        pydantic.Field(alias="order", default=None)
    )
