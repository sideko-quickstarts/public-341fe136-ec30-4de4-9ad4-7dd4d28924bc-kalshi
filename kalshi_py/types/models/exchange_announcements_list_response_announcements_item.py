import pydantic
import typing


class ExchangeAnnouncementsListResponseAnnouncementsItem(pydantic.BaseModel):
    """
    ExchangeAnnouncementsListResponseAnnouncementsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    delivery_time: typing.Optional[str] = pydantic.Field(
        alias="delivery_time", default=None
    )
    """
    The time the announcement was delivered.
    """
    message: typing.Optional[str] = pydantic.Field(alias="message", default=None)
    """
    The message contained within the announcement.
    """
    status: typing.Optional[str] = pydantic.Field(alias="status", default=None)
    type_: typing.Optional[str] = pydantic.Field(alias="type", default=None)
