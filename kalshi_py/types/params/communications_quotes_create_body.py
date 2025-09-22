import pydantic
import typing
import typing_extensions


class CommunicationsQuotesCreateBody(typing_extensions.TypedDict):
    """
    CommunicationsQuotesCreateBody
    """

    no_bid: typing_extensions.NotRequired[str]
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """

    rest_remainder: typing_extensions.NotRequired[bool]
    """
    Whether to rest the remainder of the quote after execution.
    """

    rfq_id: typing_extensions.NotRequired[str]

    yes_bid: typing_extensions.NotRequired[str]
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """


class _SerializerCommunicationsQuotesCreateBody(pydantic.BaseModel):
    """
    Serializer for CommunicationsQuotesCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    no_bid: typing.Optional[str] = pydantic.Field(alias="no_bid", default=None)
    rest_remainder: typing.Optional[bool] = pydantic.Field(
        alias="rest_remainder", default=None
    )
    rfq_id: typing.Optional[str] = pydantic.Field(alias="rfq_id", default=None)
    yes_bid: typing.Optional[str] = pydantic.Field(alias="yes_bid", default=None)
