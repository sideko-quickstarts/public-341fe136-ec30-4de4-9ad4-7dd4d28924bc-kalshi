import pydantic
import typing

from .multivariate_event_collections_lookup_list_response_lookup_points_item import (
    MultivariateEventCollectionsLookupListResponseLookupPointsItem,
)


class MultivariateEventCollectionsLookupListResponse(pydantic.BaseModel):
    """
    MultivariateEventCollectionsLookupListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    lookup_points: typing.Optional[
        typing.List[MultivariateEventCollectionsLookupListResponseLookupPointsItem]
    ] = pydantic.Field(alias="lookup_points", default=None)
    """
    List of recent lookup points in the collection.
    """
