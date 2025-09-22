import pydantic
import typing
import typing_extensions


class MultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem(
    typing_extensions.TypedDict
):
    """
    MultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem
    """

    event_ticker: typing_extensions.NotRequired[str]
    """
    Event ticker identifier.
    """

    market_ticker: typing_extensions.NotRequired[str]
    """
    Market ticker identifier.
    """

    side: typing_extensions.NotRequired[typing_extensions.Literal["no", "yes"]]
    """
    Side of the market (yes or no).
    """


class _SerializerMultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem(
    pydantic.BaseModel
):
    """
    Serializer for MultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    event_ticker: typing.Optional[str] = pydantic.Field(
        alias="event_ticker", default=None
    )
    market_ticker: typing.Optional[str] = pydantic.Field(
        alias="market_ticker", default=None
    )
    side: typing.Optional[typing_extensions.Literal["no", "yes"]] = pydantic.Field(
        alias="side", default=None
    )
