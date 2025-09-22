import pydantic
import typing

from .structured_targets_list_response_structured_targets_item_details import (
    StructuredTargetsListResponseStructuredTargetsItemDetails,
)


class StructuredTargetsListResponseStructuredTargetsItem(pydantic.BaseModel):
    """
    StructuredTargetsListResponseStructuredTargetsItem
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    details: typing.Optional[
        StructuredTargetsListResponseStructuredTargetsItemDetails
    ] = pydantic.Field(alias="details", default=None)
    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    """
    Unique identifier for the structured target.
    """
    last_updated_ts: typing.Optional[str] = pydantic.Field(
        alias="last_updated_ts", default=None
    )
    """
    Timestamp when this structured target was last updated.
    """
    name: typing.Optional[str] = pydantic.Field(alias="name", default=None)
    """
    Name of the structured target.
    """
    source_id: typing.Optional[str] = pydantic.Field(alias="source_id", default=None)
    """
    External source identifier for the structured target, if available (e.g., third-party data provider ID).
    """
    type_: typing.Optional[str] = pydantic.Field(alias="type", default=None)
    """
    Type of the structured target.
    """
