import pydantic
import typing

from .series_get_response_series import SeriesGetResponseSeries


class SeriesGetResponse(pydantic.BaseModel):
    """
    SeriesGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    series: typing.Optional[SeriesGetResponseSeries] = pydantic.Field(
        alias="series", default=None
    )
