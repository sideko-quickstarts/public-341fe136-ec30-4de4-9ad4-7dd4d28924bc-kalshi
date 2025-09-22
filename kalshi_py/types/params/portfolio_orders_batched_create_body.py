import pydantic
import typing
import typing_extensions

from .portfolio_orders_batched_create_body_orders_item import (
    PortfolioOrdersBatchedCreateBodyOrdersItem,
    _SerializerPortfolioOrdersBatchedCreateBodyOrdersItem,
)


class PortfolioOrdersBatchedCreateBody(typing_extensions.TypedDict):
    """
    PortfolioOrdersBatchedCreateBody
    """

    orders: typing_extensions.NotRequired[
        typing.List[PortfolioOrdersBatchedCreateBodyOrdersItem]
    ]
    """
    An array of individual orders to place.
    """


class _SerializerPortfolioOrdersBatchedCreateBody(pydantic.BaseModel):
    """
    Serializer for PortfolioOrdersBatchedCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    orders: typing.Optional[
        typing.List[_SerializerPortfolioOrdersBatchedCreateBodyOrdersItem]
    ] = pydantic.Field(alias="orders", default=None)
