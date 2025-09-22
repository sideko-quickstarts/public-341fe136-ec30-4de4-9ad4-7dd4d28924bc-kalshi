import pydantic
import typing

from .exchange_schedule_list_response_schedule import (
    ExchangeScheduleListResponseSchedule,
)


class ExchangeScheduleListResponse(pydantic.BaseModel):
    """
    ExchangeScheduleListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    schedule: typing.Optional[ExchangeScheduleListResponseSchedule] = pydantic.Field(
        alias="schedule", default=None
    )
