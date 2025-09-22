import pydantic
import typing


class PortfolioOrderGroupsListResponseOrderGroupsItem(pydantic.BaseModel):
    """
    PortfolioOrderGroupsListResponseOrderGroupsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    is_auto_cancel_enabled: typing.Optional[bool] = pydantic.Field(
        alias="is_auto_cancel_enabled", default=None
    )
    """
    Whether auto-cancel is enabled for this order group.
    """
