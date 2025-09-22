import pydantic
import typing

from .markets_trades_list_response_trades_item import (
    MarketsTradesListResponseTradesItem,
)


class MarketsTradesListResponse(pydantic.BaseModel):
    """
    MarketsTradesListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    The Cursor represents a pointer to the next page of records in the pagination. Use the value returned here in the cursor query parameter for this end-point to get the next page containing limit records. An empty value of this field indicates there is no next page.
    """
    trades: typing.Optional[typing.List[MarketsTradesListResponseTradesItem]] = (
        pydantic.Field(alias="trades", default=None)
    )
