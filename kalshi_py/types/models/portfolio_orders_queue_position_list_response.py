import pydantic
import typing


class PortfolioOrdersQueuePositionListResponse(pydantic.BaseModel):
    """
    PortfolioOrdersQueuePositionListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    queue_position: typing.Optional[int] = pydantic.Field(
        alias="queue_position", default=None
    )
    """
    The position of the order in the queue.
    """
