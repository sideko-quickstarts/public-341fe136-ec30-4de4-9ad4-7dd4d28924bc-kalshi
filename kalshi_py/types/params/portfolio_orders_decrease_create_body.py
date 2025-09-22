import pydantic
import typing
import typing_extensions


class PortfolioOrdersDecreaseCreateBody(typing_extensions.TypedDict):
    """
    PortfolioOrdersDecreaseCreateBody
    """

    reduce_by: typing_extensions.NotRequired[int]
    """
    Number of contracts to decrease the order's count by. One of reduce_by or reduce_to must be provided.
    """

    reduce_to: typing_extensions.NotRequired[int]
    """
    Number of contracts to decrease the order to. If the orders remaining count is lower, it does nothing. One of reduce_by or reduce_to must be provided.
    """


class _SerializerPortfolioOrdersDecreaseCreateBody(pydantic.BaseModel):
    """
    Serializer for PortfolioOrdersDecreaseCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    reduce_by: typing.Optional[int] = pydantic.Field(alias="reduce_by", default=None)
    reduce_to: typing.Optional[int] = pydantic.Field(alias="reduce_to", default=None)
