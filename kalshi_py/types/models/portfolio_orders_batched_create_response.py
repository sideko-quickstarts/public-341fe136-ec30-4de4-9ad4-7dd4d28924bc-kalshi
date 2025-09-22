import pydantic
import typing

from .portfolio_orders_batched_create_response_orders_item import (
    PortfolioOrdersBatchedCreateResponseOrdersItem,
)


class PortfolioOrdersBatchedCreateResponse(pydantic.BaseModel):
    """
    PortfolioOrdersBatchedCreateResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    orders: typing.Optional[
        typing.List[PortfolioOrdersBatchedCreateResponseOrdersItem]
    ] = pydantic.Field(alias="orders", default=None)
    """
    An array of responses corresponding to each order in the request. Each response indicates success or failure for that specific order.
    """
