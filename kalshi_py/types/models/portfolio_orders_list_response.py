import pydantic
import typing

from .portfolio_orders_list_response_orders_item import (
    PortfolioOrdersListResponseOrdersItem,
)


class PortfolioOrdersListResponse(pydantic.BaseModel):
    """
    PortfolioOrdersListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    The Cursor represents a pointer to the next page of records in the pagination. Use the value returned here in the cursor query parameter for this end-point to get the next page containing limit records. An empty value of this field indicates there is no next page.
    """
    orders: typing.Optional[typing.List[PortfolioOrdersListResponseOrdersItem]] = (
        pydantic.Field(alias="orders", default=None)
    )
