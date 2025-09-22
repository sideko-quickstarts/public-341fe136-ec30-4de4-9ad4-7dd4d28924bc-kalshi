import pydantic
import typing


class CachedEventsForecastHistoryListResponseForecastHistoryItemPercentilePointsItem(
    pydantic.BaseModel
):
    """
    CachedEventsForecastHistoryListResponseForecastHistoryItemPercentilePointsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    formatted_forecast: typing.Optional[str] = pydantic.Field(
        alias="formatted_forecast", default=None
    )
    numerical_forecast: typing.Optional[typing.Any] = pydantic.Field(
        alias="numerical_forecast", default=None
    )
    percentile: typing.Optional[int] = pydantic.Field(alias="percentile", default=None)
    raw_numerical_forecast: typing.Optional[typing.Any] = pydantic.Field(
        alias="raw_numerical_forecast", default=None
    )
