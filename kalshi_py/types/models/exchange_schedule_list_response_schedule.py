import pydantic
import typing

from .exchange_schedule_list_response_schedule_maintenance_windows_item import (
    ExchangeScheduleListResponseScheduleMaintenanceWindowsItem,
)
from .exchange_schedule_list_response_schedule_standard_hours_item import (
    ExchangeScheduleListResponseScheduleStandardHoursItem,
)


class ExchangeScheduleListResponseSchedule(pydantic.BaseModel):
    """
    ExchangeScheduleListResponseSchedule
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    maintenance_windows: typing.Optional[
        typing.List[ExchangeScheduleListResponseScheduleMaintenanceWindowsItem]
    ] = pydantic.Field(alias="maintenance_windows", default=None)
    """
    Scheduled maintenance windows, during which the exchange may be unavailable.
    """
    standard_hours: typing.Optional[
        typing.List[ExchangeScheduleListResponseScheduleStandardHoursItem]
    ] = pydantic.Field(alias="standard_hours", default=None)
    """
    The standard operating hours of the exchange. All times are expressed in ET. Outside of these times trading will be unavailable.
    """
