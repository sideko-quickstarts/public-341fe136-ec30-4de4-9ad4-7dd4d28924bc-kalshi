import pydantic
import typing


class SeriesListResponseSeriesItemSettlementSourcesItem(pydantic.BaseModel):
    """
    SeriesListResponseSeriesItemSettlementSourcesItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    """
    The official name of the settlement source.
    """
    url: typing.Optional[str] = pydantic.Field(alias="url", default=None)
    """
    The URL of the settlement source.
    """
