import pydantic
import typing


class PortfolioOrdersQueuePositionsListResponseQueuePositionsItem(pydantic.BaseModel):
    """
    PortfolioOrdersQueuePositionsListResponseQueuePositionsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    market_ticker: typing.Optional[str] = pydantic.Field(
        alias="market_ticker", default=None
    )
    order_id: typing.Optional[str] = pydantic.Field(alias="order_id", default=None)
    queue_position: typing.Optional[int] = pydantic.Field(
        alias="queue_position", default=None
    )
