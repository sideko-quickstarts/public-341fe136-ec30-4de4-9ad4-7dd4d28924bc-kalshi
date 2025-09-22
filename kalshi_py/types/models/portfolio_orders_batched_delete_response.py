import pydantic
import typing

from .portfolio_orders_batched_delete_response_orders_item import (
    PortfolioOrdersBatchedDeleteResponseOrdersItem,
)


class PortfolioOrdersBatchedDeleteResponse(pydantic.BaseModel):
    """
    PortfolioOrdersBatchedDeleteResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    orders: typing.Optional[
        typing.List[PortfolioOrdersBatchedDeleteResponseOrdersItem]
    ] = pydantic.Field(alias="orders", default=None)
    """
    An array of responses corresponding to each order cancellation request. Each response indicates success or failure for that specific cancellation.
    """
