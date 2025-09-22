import pydantic
import typing

from .cached_events_forecast_history_list_response_forecast_history_item_percentile_points_item import (
    CachedEventsForecastHistoryListResponseForecastHistoryItemPercentilePointsItem,
)


class CachedEventsForecastHistoryListResponseForecastHistoryItem(pydantic.BaseModel):
    """
    CachedEventsForecastHistoryListResponseForecastHistoryItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    end_period_ts: typing.Optional[int] = pydantic.Field(
        alias="end_period_ts", default=None
    )
    event_ticker: typing.Optional[str] = pydantic.Field(
        alias="event_ticker", default=None
    )
    percentile_points: typing.Optional[
        typing.List[
            CachedEventsForecastHistoryListResponseForecastHistoryItemPercentilePointsItem
        ]
    ] = pydantic.Field(alias="percentile_points", default=None)
    period_interval: typing.Optional[int] = pydantic.Field(
        alias="period_interval", default=None
    )
