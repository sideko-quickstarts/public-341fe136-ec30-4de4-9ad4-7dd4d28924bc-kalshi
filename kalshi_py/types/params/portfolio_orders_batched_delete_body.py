import pydantic
import typing
import typing_extensions


class PortfolioOrdersBatchedDeleteBody(typing_extensions.TypedDict):
    """
    PortfolioOrdersBatchedDeleteBody
    """

    ids: typing_extensions.NotRequired[typing.List[str]]
    """
    An array of order IDs to cancel.
    """


class _SerializerPortfolioOrdersBatchedDeleteBody(pydantic.BaseModel):
    """
    Serializer for PortfolioOrdersBatchedDeleteBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    ids: typing.Optional[typing.List[str]] = pydantic.Field(alias="ids", default=None)
