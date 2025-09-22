import pydantic
import typing
import typing_extensions


class CommunicationsRfqsCreateBody(typing_extensions.TypedDict):
    """
    CommunicationsRfqsCreateBody
    """

    contracts: typing_extensions.NotRequired[int]
    """
    The number of contracts for the RFQ.
    """

    market_ticker: typing_extensions.NotRequired[str]
    """
    The ticker of the market for which to create an RFQ.
    """

    rest_remainder: typing_extensions.NotRequired[bool]
    """
    Whether to rest the remainder of the RFQ after execution.
    """

    target_cost_centi_cents: typing_extensions.NotRequired[int]


class _SerializerCommunicationsRfqsCreateBody(pydantic.BaseModel):
    """
    Serializer for CommunicationsRfqsCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    contracts: typing.Optional[int] = pydantic.Field(alias="contracts", default=None)
    market_ticker: typing.Optional[str] = pydantic.Field(
        alias="market_ticker", default=None
    )
    rest_remainder: typing.Optional[bool] = pydantic.Field(
        alias="rest_remainder", default=None
    )
    target_cost_centi_cents: typing.Optional[int] = pydantic.Field(
        alias="target_cost_centi_cents", default=None
    )
