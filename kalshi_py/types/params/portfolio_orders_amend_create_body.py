import pydantic
import typing
import typing_extensions


class PortfolioOrdersAmendCreateBody(typing_extensions.TypedDict):
    """
    PortfolioOrdersAmendCreateBody
    """

    action: typing_extensions.NotRequired[typing_extensions.Literal["buy", "sell"]]
    """
    Specifies if this is a buy or sell order. Cannot be amended and is validated against original order.
    """

    client_order_id: typing_extensions.NotRequired[str]

    count: typing_extensions.NotRequired[int]
    """
    New total number of contracts for the order. This is the desired final count, not a delta.
    """

    no_price: typing_extensions.NotRequired[int]

    no_price_dollars: typing_extensions.NotRequired[str]
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """

    side: typing_extensions.NotRequired[typing_extensions.Literal["no", "yes"]]
    """
    Side of the order (yes or no). Cannot be amended and is validated against original order.
    """

    ticker: typing_extensions.NotRequired[str]
    """
    Market ticker. Cannot be amended and is validated against original order.
    """

    updated_client_order_id: typing_extensions.NotRequired[str]

    yes_price: typing_extensions.NotRequired[int]

    yes_price_dollars: typing_extensions.NotRequired[str]
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """


class _SerializerPortfolioOrdersAmendCreateBody(pydantic.BaseModel):
    """
    Serializer for PortfolioOrdersAmendCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    action: typing.Optional[typing_extensions.Literal["buy", "sell"]] = pydantic.Field(
        alias="action", default=None
    )
    client_order_id: typing.Optional[str] = pydantic.Field(
        alias="client_order_id", default=None
    )
    count: typing.Optional[int] = pydantic.Field(alias="count", default=None)
    no_price: typing.Optional[int] = pydantic.Field(alias="no_price", default=None)
    no_price_dollars: typing.Optional[str] = pydantic.Field(
        alias="no_price_dollars", default=None
    )
    side: typing.Optional[typing_extensions.Literal["no", "yes"]] = pydantic.Field(
        alias="side", default=None
    )
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    updated_client_order_id: typing.Optional[str] = pydantic.Field(
        alias="updated_client_order_id", default=None
    )
    yes_price: typing.Optional[int] = pydantic.Field(alias="yes_price", default=None)
    yes_price_dollars: typing.Optional[str] = pydantic.Field(
        alias="yes_price_dollars", default=None
    )
