import pydantic
import typing


class MultivariateEventCollectionsCreateResponse(pydantic.BaseModel):
    """
    MultivariateEventCollectionsCreateResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    event_ticker: typing.Optional[str] = pydantic.Field(
        alias="event_ticker", default=None
    )
    """
    Event ticker for the created market.
    """
    market_ticker: typing.Optional[str] = pydantic.Field(
        alias="market_ticker", default=None
    )
    """
    Market ticker for the created market.
    """
