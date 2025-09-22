import pydantic
import typing

from .events_get_response_event import EventsGetResponseEvent
from .events_get_response_markets_item import EventsGetResponseMarketsItem


class EventsGetResponse(pydantic.BaseModel):
    """
    EventsGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    event: typing.Optional[EventsGetResponseEvent] = pydantic.Field(
        alias="event", default=None
    )
    markets: typing.Optional[typing.List[EventsGetResponseMarketsItem]] = (
        pydantic.Field(alias="markets", default=None)
    )
