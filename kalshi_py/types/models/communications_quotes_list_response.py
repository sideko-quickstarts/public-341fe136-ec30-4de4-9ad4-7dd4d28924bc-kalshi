import pydantic
import typing

from .communications_quotes_list_response_quotes_item import (
    CommunicationsQuotesListResponseQuotesItem,
)


class CommunicationsQuotesListResponse(pydantic.BaseModel):
    """
    CommunicationsQuotesListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    cursor: typing.Optional[str] = pydantic.Field(alias="cursor", default=None)
    """
    Cursor for pagination to get the next page of results.
    """
    quotes: typing.Optional[typing.List[CommunicationsQuotesListResponseQuotesItem]] = (
        pydantic.Field(alias="quotes", default=None)
    )
    """
    List of quotes matching the query criteria.
    """
