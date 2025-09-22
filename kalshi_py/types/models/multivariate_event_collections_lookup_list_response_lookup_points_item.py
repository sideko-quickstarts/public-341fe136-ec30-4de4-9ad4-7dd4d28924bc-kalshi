import pydantic
import typing

from .multivariate_event_collections_lookup_list_response_lookup_points_item_selected_markets_item import (
    MultivariateEventCollectionsLookupListResponseLookupPointsItemSelectedMarketsItem,
)


class MultivariateEventCollectionsLookupListResponseLookupPointsItem(
    pydantic.BaseModel
):
    """
    MultivariateEventCollectionsLookupListResponseLookupPointsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    event_ticker: typing.Optional[str] = pydantic.Field(
        alias="event_ticker", default=None
    )
    """
    Event ticker for the lookup point.
    """
    last_queried_ts: typing.Optional[str] = pydantic.Field(
        alias="last_queried_ts", default=None
    )
    """
    Timestamp when this lookup was last queried.
    """
    market_ticker: typing.Optional[str] = pydantic.Field(
        alias="market_ticker", default=None
    )
    """
    Market ticker for the lookup point.
    """
    selected_markets: typing.Optional[
        typing.List[
            MultivariateEventCollectionsLookupListResponseLookupPointsItemSelectedMarketsItem
        ]
    ] = pydantic.Field(alias="selected_markets", default=None)
    """
    Markets that were selected for this lookup.
    """
