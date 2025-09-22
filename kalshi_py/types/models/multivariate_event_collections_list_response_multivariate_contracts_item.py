import pydantic
import typing

from .multivariate_event_collections_list_response_multivariate_contracts_item_associated_events_item import (
    MultivariateEventCollectionsListResponseMultivariateContractsItemAssociatedEventsItem,
)


class MultivariateEventCollectionsListResponseMultivariateContractsItem(
    pydantic.BaseModel
):
    """
    MultivariateEventCollectionsListResponseMultivariateContractsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    associated_event_tickers: typing.Optional[typing.List[str]] = pydantic.Field(
        alias="associated_event_tickers", default=None
    )
    """
    [DEPRECATED - Use associated_events instead] A list of events associated with the collection. Markets in these events can be passed as inputs to the Lookup and Create endpoints.
    """
    associated_events: typing.Optional[
        typing.List[
            MultivariateEventCollectionsListResponseMultivariateContractsItemAssociatedEventsItem
        ]
    ] = pydantic.Field(alias="associated_events", default=None)
    """
    List of events with their individual configuration.
    """
    close_date: typing.Optional[str] = pydantic.Field(alias="close_date", default=None)
    """
    The close date of the collection. After this time, the collection cannot be interacted with.
    """
    collection_ticker: typing.Optional[str] = pydantic.Field(
        alias="collection_ticker", default=None
    )
    """
    Unique identifier for the collection.
    """
    description: typing.Optional[str] = pydantic.Field(
        alias="description", default=None
    )
    """
    Short description of the collection.
    """
    functional_description: typing.Optional[str] = pydantic.Field(
        alias="functional_description", default=None
    )
    """
    A functional description of the collection describing how inputs affect the output.
    """
    is_all_yes: typing.Optional[bool] = pydantic.Field(alias="is_all_yes", default=None)
    """
    [DEPRECATED - Use associated_events instead] Whether the collection requires that only the market side of 'yes' may be used.
    """
    is_ordered: typing.Optional[bool] = pydantic.Field(alias="is_ordered", default=None)
    """
    Whether the collection is ordered. If true, the order of markets passed into Lookup/Create affects the output. If false, the order does not matter.
    """
    is_single_market_per_event: typing.Optional[bool] = pydantic.Field(
        alias="is_single_market_per_event", default=None
    )
    """
    [DEPRECATED - Use associated_events instead] Whether the collection accepts multiple markets from the same event passed into Lookup/Create.
    """
    open_date: typing.Optional[str] = pydantic.Field(alias="open_date", default=None)
    """
    The open date of the collection. Before this time, the collection cannot be interacted with.
    """
    series_ticker: typing.Optional[str] = pydantic.Field(
        alias="series_ticker", default=None
    )
    """
    Series associated with the collection. Events produced in the collection will be associated with this series.
    """
    size_max: typing.Optional[int] = pydantic.Field(alias="size_max", default=None)
    """
    The maximum number of markets that must be passed into Lookup/Create (inclusive).
    """
    size_min: typing.Optional[int] = pydantic.Field(alias="size_min", default=None)
    """
    The minimum number of markets that must be passed into Lookup/Create (inclusive).
    """
    title: typing.Optional[str] = pydantic.Field(alias="title", default=None)
    """
    Title of the collection.
    """
