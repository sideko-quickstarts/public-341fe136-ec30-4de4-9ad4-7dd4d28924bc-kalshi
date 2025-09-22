import pydantic
import typing


class ExchangeScheduleListResponseScheduleMaintenanceWindowsItem(pydantic.BaseModel):
    """
    ExchangeScheduleListResponseScheduleMaintenanceWindowsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    end_datetime: typing.Optional[str] = pydantic.Field(
        alias="end_datetime", default=None
    )
    """
    End date and time of the maintenance window.
    """
    start_datetime: typing.Optional[str] = pydantic.Field(
        alias="start_datetime", default=None
    )
    """
    Start date and time of the maintenance window.
    """
