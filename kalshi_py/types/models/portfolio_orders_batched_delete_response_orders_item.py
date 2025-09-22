import pydantic
import typing

from .portfolio_orders_batched_delete_response_orders_item_error import (
    PortfolioOrdersBatchedDeleteResponseOrdersItemError,
)
from .portfolio_orders_batched_delete_response_orders_item_order import (
    PortfolioOrdersBatchedDeleteResponseOrdersItemOrder,
)


class PortfolioOrdersBatchedDeleteResponseOrdersItem(pydantic.BaseModel):
    """
    PortfolioOrdersBatchedDeleteResponseOrdersItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    error: typing.Optional[PortfolioOrdersBatchedDeleteResponseOrdersItemError] = (
        pydantic.Field(alias="error", default=None)
    )
    order: typing.Optional[PortfolioOrdersBatchedDeleteResponseOrdersItemOrder] = (
        pydantic.Field(alias="order", default=None)
    )
    order_id: typing.Optional[str] = pydantic.Field(alias="order_id", default=None)
    reduced_by: typing.Optional[int] = pydantic.Field(alias="reduced_by", default=None)
    """
    The number of contracts that were successfully canceled from this order.
    """
