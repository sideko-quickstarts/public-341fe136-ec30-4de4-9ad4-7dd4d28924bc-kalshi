import pydantic
import typing

from .events_metadata_list_response_settlement_sources_item import (
    EventsMetadataListResponseSettlementSourcesItem,
)


class EventsMetadataListResponse(pydantic.BaseModel):
    """
    EventsMetadataListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    competition: typing.Optional[str] = pydantic.Field(
        alias="competition", default=None
    )
    competition_scope: typing.Optional[str] = pydantic.Field(
        alias="competition_scope", default=None
    )
    image_url: typing.Optional[str] = pydantic.Field(alias="image_url", default=None)
    settlement_sources: typing.Optional[
        typing.List[EventsMetadataListResponseSettlementSourcesItem]
    ] = pydantic.Field(alias="settlement_sources", default=None)
