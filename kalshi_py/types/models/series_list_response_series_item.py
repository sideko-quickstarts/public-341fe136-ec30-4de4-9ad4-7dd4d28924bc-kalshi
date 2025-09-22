import pydantic
import typing
import typing_extensions

from .series_list_response_series_item_product_metadata import (
    SeriesListResponseSeriesItemProductMetadata,
)
from .series_list_response_series_item_settlement_sources_item import (
    SeriesListResponseSeriesItemSettlementSourcesItem,
)


class SeriesListResponseSeriesItem(pydantic.BaseModel):
    """
    SeriesListResponseSeriesItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    additional_prohibitions: typing.Optional[typing.List[str]] = pydantic.Field(
        alias="additional_prohibitions", default=None
    )
    """
    AdditionalProhibitions is a list of additional trading prohibitions for this series.
    """
    category: typing.Optional[str] = pydantic.Field(alias="category", default=None)
    """
    Category specifies the category which this series belongs to.
    """
    contract_terms_url: typing.Optional[str] = pydantic.Field(
        alias="contract_terms_url", default=None
    )
    """
    ContractTermsUrl is the URL to the current terms of the contract underlying the series.
    """
    contract_url: typing.Optional[str] = pydantic.Field(
        alias="contract_url", default=None
    )
    """
    ContractUrl provides a direct link to the original filing of the contract which underlies the series.
    """
    fee_multiplier: typing.Optional[float] = pydantic.Field(
        alias="fee_multiplier", default=None
    )
    """
    FeeMultiplier is a floating point multiplier applied to the fee calculations.
    """
    fee_type: typing.Optional[
        typing_extensions.Literal["flat", "quadratic", "quadratic_with_maker_fees"]
    ] = pydantic.Field(alias="fee_type", default=None)
    """
    FeeType is a string representing the series' fee structure. Fee structures can be found at https://kalshi.com/docs/kalshi-fee-schedule.pdf. 'quadratic' is described by the General Trading Fees Table, 'quadratic_with_maker_fees' is described by the General Trading Fees Table with maker fees described in the Maker Fees section, 'flat' is described by the Specific Trading Fees Table.
    """
    frequency: typing.Optional[str] = pydantic.Field(alias="frequency", default=None)
    """
    Description of the frequency of the series. There is no fixed value set here, but will be something human-readable like: weekly, daily, one-off.
    """
    product_metadata: typing.Optional[SeriesListResponseSeriesItemProductMetadata] = (
        pydantic.Field(alias="product_metadata", default=None)
    )
    settlement_sources: typing.Optional[
        typing.List[SeriesListResponseSeriesItemSettlementSourcesItem]
    ] = pydantic.Field(alias="settlement_sources", default=None)
    """
    SettlementSources specifies the official sources used for the determination of markets within the series. Methodology is defined in the rulebook.
    """
    tags: typing.Optional[typing.List[str]] = pydantic.Field(alias="tags", default=None)
    """
    Tags specifies the subjects that this series relates to, multiple series from different categories can have the same tags.
    """
    ticker: typing.Optional[str] = pydantic.Field(alias="ticker", default=None)
    """
    Ticker that identifies this series.
    """
    title: typing.Optional[str] = pydantic.Field(alias="title", default=None)
    """
    Title describing the series. For full context use you should use this field with the title field of the events belonging to this series.
    """
