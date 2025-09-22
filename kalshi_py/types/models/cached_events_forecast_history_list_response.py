import pydantic
import typing

from .cached_events_forecast_history_list_response_forecast_history_item import (
    CachedEventsForecastHistoryListResponseForecastHistoryItem,
)


class CachedEventsForecastHistoryListResponse(pydantic.BaseModel):
    """
    CachedEventsForecastHistoryListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    forecast_history: typing.Optional[
        typing.List[CachedEventsForecastHistoryListResponseForecastHistoryItem]
    ] = pydantic.Field(alias="forecast_history", default=None)
