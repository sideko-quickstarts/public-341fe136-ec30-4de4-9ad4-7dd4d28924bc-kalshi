import pydantic
import typing

from .portfolio_settlements_list_response_settlements_item import (
    PortfolioSettlementsListResponseSettlementsItem,
)


class PortfolioSettlementsListResponse(pydantic.BaseModel):
    """
    PortfolioSettlementsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    The Cursor represents a pointer to the next page of records in the pagination. Use the value returned here in the cursor query parameter for this end-point to get the next page containing limit records. An empty value of this field indicates there is no next page.
    """
    settlements: typing.Optional[
        typing.List[PortfolioSettlementsListResponseSettlementsItem]
    ] = pydantic.Field(alias="settlements", default=None)
    """
    Settlement summaries for all markets the user participated in.
    """
