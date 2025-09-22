import pydantic
import typing

from .markets_list_response_markets_item import MarketsListResponseMarketsItem


class MarketsListResponse(pydantic.BaseModel):
    """
    MarketsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    markets: typing.Optional[typing.List[MarketsListResponseMarketsItem]] = (
        pydantic.Field(alias="markets", default=None)
    )
