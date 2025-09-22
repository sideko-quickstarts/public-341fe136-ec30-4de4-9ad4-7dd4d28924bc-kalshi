import pydantic
import typing

from .structured_targets_list_response_structured_targets_item import (
    StructuredTargetsListResponseStructuredTargetsItem,
)


class StructuredTargetsListResponse(pydantic.BaseModel):
    """
    StructuredTargetsListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    Pagination cursor for the next page. Empty if there are no more results.
    """
    structured_targets: typing.Optional[
        typing.List[StructuredTargetsListResponseStructuredTargetsItem]
    ] = pydantic.Field(alias="structured_targets", default=None)
    """
    Array of structured targets matching the query criteria.
    """
