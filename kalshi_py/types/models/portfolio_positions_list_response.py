import pydantic
import typing

from .portfolio_positions_list_response_event_positions_item import (
    PortfolioPositionsListResponseEventPositionsItem,
)
from .portfolio_positions_list_response_market_positions_item import (
    PortfolioPositionsListResponseMarketPositionsItem,
)


class PortfolioPositionsListResponse(pydantic.BaseModel):
    """
    PortfolioPositionsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    The Cursor represents a pointer to the next page of records in the pagination. Use the value returned here in the cursor query parameter for this end-point to get the next page containing limit records. An empty value of this field indicates there is no next page.
    """
    event_positions: typing.Optional[
        typing.List[PortfolioPositionsListResponseEventPositionsItem]
    ] = pydantic.Field(alias="event_positions", default=None)
    """
    List of event positions.
    """
    market_positions: typing.Optional[
        typing.List[PortfolioPositionsListResponseMarketPositionsItem]
    ] = pydantic.Field(alias="market_positions", default=None)
    """
    List of market positions.
    """
