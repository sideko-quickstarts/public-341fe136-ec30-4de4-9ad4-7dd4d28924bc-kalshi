import pydantic
import typing

from .portfolio_orders_queue_positions_list_response_queue_positions_item import (
    PortfolioOrdersQueuePositionsListResponseQueuePositionsItem,
)


class PortfolioOrdersQueuePositionsListResponse(pydantic.BaseModel):
    """
    PortfolioOrdersQueuePositionsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    queue_positions: typing.Optional[
        typing.List[PortfolioOrdersQueuePositionsListResponseQueuePositionsItem]
    ] = pydantic.Field(alias="queue_positions", default=None)
