import pydantic
import typing

from .exchange_announcements_list_response_announcements_item import (
    ExchangeAnnouncementsListResponseAnnouncementsItem,
)


class ExchangeAnnouncementsListResponse(pydantic.BaseModel):
    """
    ExchangeAnnouncementsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    announcements: typing.Optional[
        typing.List[ExchangeAnnouncementsListResponseAnnouncementsItem]
    ] = pydantic.Field(alias="announcements", default=None)
    """
    A list of exchange-wide announcements.
    """
