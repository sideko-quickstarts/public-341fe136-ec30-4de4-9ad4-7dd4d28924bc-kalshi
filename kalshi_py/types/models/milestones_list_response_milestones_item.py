import pydantic
import typing

from .milestones_list_response_milestones_item_details import (
    MilestonesListResponseMilestonesItemDetails,
)


class MilestonesListResponseMilestonesItem(pydantic.BaseModel):
    """
    MilestonesListResponseMilestonesItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    category: typing.Optional[str] = pydantic.Field(alias="category", default=None)
    """
    Category of the milestone.
    """
    details: typing.Optional[MilestonesListResponseMilestonesItemDetails] = (
        pydantic.Field(alias="details", default=None)
    )
    end_date: typing.Optional[str] = pydantic.Field(alias="end_date", default=None)
    """
    End date of the milestone, if any.
    """
    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    """
    Unique identifier for the milestone.
    """
    last_updated_ts: typing.Optional[str] = pydantic.Field(
        alias="last_updated_ts", default=None
    )
    """
    Last time this structured target was updated.
    """
    notification_message: typing.Optional[str] = pydantic.Field(
        alias="notification_message", default=None
    )
    """
    Notification message for the milestone.
    """
    primary_event_tickers: typing.Optional[typing.List[str]] = pydantic.Field(
        alias="primary_event_tickers", default=None
    )
    """
    List of event tickers directly related to the outcome of this milestone.
    """
    related_event_tickers: typing.Optional[typing.List[str]] = pydantic.Field(
        alias="related_event_tickers", default=None
    )
    """
    List of event tickers related to this milestone.
    """
    source_id: typing.Optional[str] = pydantic.Field(alias="source_id", default=None)
    """
    Source id of milestone if available.
    """
    start_date: typing.Optional[str] = pydantic.Field(alias="start_date", default=None)
    """
    Start date of the milestone.
    """
    title: typing.Optional[str] = pydantic.Field(alias="title", default=None)
    """
    Title of the milestone.
    """
    type_: typing.Optional[str] = pydantic.Field(alias="type", default=None)
    """
    Type of the milestone.
    """
