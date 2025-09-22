import pydantic
import typing

from .portfolio_order_groups_list_response_order_groups_item import (
    PortfolioOrderGroupsListResponseOrderGroupsItem,
)


class PortfolioOrderGroupsListResponse(pydantic.BaseModel):
    """
    PortfolioOrderGroupsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    order_groups: typing.Optional[
        typing.List[PortfolioOrderGroupsListResponseOrderGroupsItem]
    ] = pydantic.Field(alias="order_groups", default=None)
