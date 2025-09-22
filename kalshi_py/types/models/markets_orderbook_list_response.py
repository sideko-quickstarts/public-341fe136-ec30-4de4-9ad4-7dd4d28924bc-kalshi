import pydantic
import typing

from .markets_orderbook_list_response_orderbook import (
    MarketsOrderbookListResponseOrderbook,
)


class MarketsOrderbookListResponse(pydantic.BaseModel):
    """
    MarketsOrderbookListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    orderbook: typing.Optional[MarketsOrderbookListResponseOrderbook] = pydantic.Field(
        alias="orderbook", default=None
    )
