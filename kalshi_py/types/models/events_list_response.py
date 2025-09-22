import pydantic
import typing

from .events_list_response_events_item import EventsListResponseEventsItem


class EventsListResponse(pydantic.BaseModel):
    """
    EventsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    Pagination cursor for the next page. Empty if there are no more results.
    """
    events: typing.Optional[typing.List[EventsListResponseEventsItem]] = pydantic.Field(
        alias="events", default=None
    )
    """
    Array of events matching the query criteria.
    """
