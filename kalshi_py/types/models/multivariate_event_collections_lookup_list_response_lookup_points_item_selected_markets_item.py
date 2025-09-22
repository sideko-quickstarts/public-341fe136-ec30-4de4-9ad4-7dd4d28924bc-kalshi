import pydantic
import typing
import typing_extensions


class MultivariateEventCollectionsLookupListResponseLookupPointsItemSelectedMarketsItem(
    pydantic.BaseModel
):
    """
    MultivariateEventCollectionsLookupListResponseLookupPointsItemSelectedMarketsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    event_ticker: typing.Optional[str] = pydantic.Field(
        alias="event_ticker", default=None
    )
    """
    Event ticker identifier.
    """
    market_ticker: typing.Optional[str] = pydantic.Field(
        alias="market_ticker", default=None
    )
    """
    Market ticker identifier.
    """
    side: typing.Optional[typing_extensions.Literal["no", "yes"]] = pydantic.Field(
        alias="side", default=None
    )
    """
    Side of the market (yes or no).
    """
