import pydantic
import typing

from .exchange_schedule_list_response_schedule_standard_hours_item_friday_item import (
    ExchangeScheduleListResponseScheduleStandardHoursItemFridayItem,
)
from .exchange_schedule_list_response_schedule_standard_hours_item_monday_item import (
    ExchangeScheduleListResponseScheduleStandardHoursItemMondayItem,
)
from .exchange_schedule_list_response_schedule_standard_hours_item_saturday_item import (
    ExchangeScheduleListResponseScheduleStandardHoursItemSaturdayItem,
)
from .exchange_schedule_list_response_schedule_standard_hours_item_sunday_item import (
    ExchangeScheduleListResponseScheduleStandardHoursItemSundayItem,
)
from .exchange_schedule_list_response_schedule_standard_hours_item_thursday_item import (
    ExchangeScheduleListResponseScheduleStandardHoursItemThursdayItem,
)
from .exchange_schedule_list_response_schedule_standard_hours_item_tuesday_item import (
    ExchangeScheduleListResponseScheduleStandardHoursItemTuesdayItem,
)
from .exchange_schedule_list_response_schedule_standard_hours_item_wednesday_item import (
    ExchangeScheduleListResponseScheduleStandardHoursItemWednesdayItem,
)


class ExchangeScheduleListResponseScheduleStandardHoursItem(pydantic.BaseModel):
    """
    ExchangeScheduleListResponseScheduleStandardHoursItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    end_time: typing.Optional[str] = pydantic.Field(alias="end_time", default=None)
    """
    End date and time for when this weekly schedule is no longer effective.
    """
    friday: typing.Optional[
        typing.List[ExchangeScheduleListResponseScheduleStandardHoursItemFridayItem]
    ] = pydantic.Field(alias="friday", default=None)
    """
    Trading hours for Friday. May contain multiple sessions.
    """
    monday: typing.Optional[
        typing.List[ExchangeScheduleListResponseScheduleStandardHoursItemMondayItem]
    ] = pydantic.Field(alias="monday", default=None)
    """
    Trading hours for Monday. May contain multiple sessions.
    """
    saturday: typing.Optional[
        typing.List[ExchangeScheduleListResponseScheduleStandardHoursItemSaturdayItem]
    ] = pydantic.Field(alias="saturday", default=None)
    """
    Trading hours for Saturday. May contain multiple sessions.
    """
    start_time: typing.Optional[str] = pydantic.Field(alias="start_time", default=None)
    """
    Start date and time for when this weekly schedule is effective.
    """
    sunday: typing.Optional[
        typing.List[ExchangeScheduleListResponseScheduleStandardHoursItemSundayItem]
    ] = pydantic.Field(alias="sunday", default=None)
    """
    Trading hours for Sunday. May contain multiple sessions.
    """
    thursday: typing.Optional[
        typing.List[ExchangeScheduleListResponseScheduleStandardHoursItemThursdayItem]
    ] = pydantic.Field(alias="thursday", default=None)
    """
    Trading hours for Thursday. May contain multiple sessions.
    """
    tuesday: typing.Optional[
        typing.List[ExchangeScheduleListResponseScheduleStandardHoursItemTuesdayItem]
    ] = pydantic.Field(alias="tuesday", default=None)
    """
    Trading hours for Tuesday. May contain multiple sessions.
    """
    wednesday: typing.Optional[
        typing.List[ExchangeScheduleListResponseScheduleStandardHoursItemWednesdayItem]
    ] = pydantic.Field(alias="wednesday", default=None)
    """
    Trading hours for Wednesday. May contain multiple sessions.
    """
