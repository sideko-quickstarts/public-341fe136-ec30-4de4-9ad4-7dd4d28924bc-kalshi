import pydantic
import typing

from .series_list_response_series_item import SeriesListResponseSeriesItem


class SeriesListResponse(pydantic.BaseModel):
    """
    SeriesListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    series: typing.Optional[typing.List[SeriesListResponseSeriesItem]] = pydantic.Field(
        alias="series", default=None
    )
    """
    List of series data.
    """
