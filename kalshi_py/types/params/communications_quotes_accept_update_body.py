import pydantic
import typing
import typing_extensions


class CommunicationsQuotesAcceptUpdateBody(typing_extensions.TypedDict):
    """
    CommunicationsQuotesAcceptUpdateBody
    """

    accepted_side: typing_extensions.NotRequired[typing_extensions.Literal["no", "yes"]]
    """
    The side of the quote to accept (yes or no).
    """


class _SerializerCommunicationsQuotesAcceptUpdateBody(pydantic.BaseModel):
    """
    Serializer for CommunicationsQuotesAcceptUpdateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    accepted_side: typing.Optional[typing_extensions.Literal["no", "yes"]] = (
        pydantic.Field(alias="accepted_side", default=None)
    )
