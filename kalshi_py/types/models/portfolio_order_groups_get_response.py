import pydantic
import typing


class PortfolioOrderGroupsGetResponse(pydantic.BaseModel):
    """
    PortfolioOrderGroupsGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    is_auto_cancel_enabled: typing.Optional[bool] = pydantic.Field(
        alias="is_auto_cancel_enabled", default=None
    )
    """
    Whether auto-cancel is enabled for this order group.
    """
    orders: typing.Optional[typing.List[str]] = pydantic.Field(
        alias="orders", default=None
    )
    """
    List of order IDs that belong to this order group.
    """
