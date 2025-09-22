import pydantic
import typing

from .markets_get_response_market import MarketsGetResponseMarket


class MarketsGetResponse(pydantic.BaseModel):
    """
    MarketsGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    market: typing.Optional[MarketsGetResponseMarket] = pydantic.Field(
        alias="market", default=None
    )
    """
    Contains information about a market
    """
