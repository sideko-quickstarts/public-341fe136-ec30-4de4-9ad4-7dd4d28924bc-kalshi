import pydantic
import typing


class ExchangeScheduleListResponseScheduleStandardHoursItemSaturdayItem(
    pydantic.BaseModel
):
    """
    ExchangeScheduleListResponseScheduleStandardHoursItemSaturdayItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    close_time: typing.Optional[str] = pydantic.Field(alias="close_time", default=None)
    """
    Closing time in ET (Eastern Time) format HH:MM.
    """
    open_time: typing.Optional[str] = pydantic.Field(alias="open_time", default=None)
    """
    Opening time in ET (Eastern Time) format HH:MM.
    """
