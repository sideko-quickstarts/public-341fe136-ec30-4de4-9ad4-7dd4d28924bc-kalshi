import pydantic
import typing


class PortfolioOrderGroupsCreateCreateResponse(pydantic.BaseModel):
    """
    PortfolioOrderGroupsCreateCreateResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    order_group_id: typing.Optional[str] = pydantic.Field(
        alias="order_group_id", default=None
    )
