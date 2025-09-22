import pydantic
import typing
import typing_extensions

from .multivariate_event_collections_create_body_selected_markets_item import (
    MultivariateEventCollectionsCreateBodySelectedMarketsItem,
    _SerializerMultivariateEventCollectionsCreateBodySelectedMarketsItem,
)


class MultivariateEventCollectionsCreateBody(typing_extensions.TypedDict):
    """
    MultivariateEventCollectionsCreateBody
    """

    selected_markets: typing_extensions.NotRequired[
        typing.List[MultivariateEventCollectionsCreateBodySelectedMarketsItem]
    ]
    """
    List of selected markets that act as parameters to determine which market is created.
    """


class _SerializerMultivariateEventCollectionsCreateBody(pydantic.BaseModel):
    """
    Serializer for MultivariateEventCollectionsCreateBody handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    selected_markets: typing.Optional[
        typing.List[
            _SerializerMultivariateEventCollectionsCreateBodySelectedMarketsItem
        ]
    ] = pydantic.Field(alias="selected_markets", default=None)
