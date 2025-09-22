import pydantic
import typing


class MultivariateEventCollectionsListResponseMultivariateContractsItemAssociatedEventsItem(
    pydantic.BaseModel
):
    """
    MultivariateEventCollectionsListResponseMultivariateContractsItemAssociatedEventsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    active_quoters: typing.Optional[typing.List[str]] = pydantic.Field(
        alias="active_quoters", default=None
    )
    """
    List of active quoters for this event.
    """
    is_yes_only: typing.Optional[bool] = pydantic.Field(
        alias="is_yes_only", default=None
    )
    """
    Whether only the 'yes' side can be used for this event.
    """
    size_max: typing.Optional[int] = pydantic.Field(alias="size_max", default=None)
    """
    Maximum number of markets from this event (inclusive). Null means no limit.
    """
    size_min: typing.Optional[int] = pydantic.Field(alias="size_min", default=None)
    """
    Minimum number of markets from this event (inclusive). Null means no limit.
    """
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    """
    The event ticker.
    """
