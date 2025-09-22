import pydantic
import typing
import typing_extensions

from .multivariate_event_collections_lookup_update_body_selected_markets_item import (
    MultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem,
    _SerializerMultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem,
)


class MultivariateEventCollectionsLookupUpdateBody(typing_extensions.TypedDict):
    """
    MultivariateEventCollectionsLookupUpdateBody
    """

    selected_markets: typing_extensions.NotRequired[
        typing.List[MultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem]
    ]
    """
    List of selected markets that act as parameters to determine which market is produced.
    """


class _SerializerMultivariateEventCollectionsLookupUpdateBody(pydantic.BaseModel):
    """
    Serializer for MultivariateEventCollectionsLookupUpdateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    selected_markets: typing.Optional[
        typing.List[
            _SerializerMultivariateEventCollectionsLookupUpdateBodySelectedMarketsItem
        ]
    ] = pydantic.Field(alias="selected_markets", default=None)
