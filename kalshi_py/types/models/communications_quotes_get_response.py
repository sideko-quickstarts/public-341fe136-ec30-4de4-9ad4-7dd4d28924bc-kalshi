import pydantic
import typing

from .communications_quotes_get_response_quote import (
    CommunicationsQuotesGetResponseQuote,
)


class CommunicationsQuotesGetResponse(pydantic.BaseModel):
    """
    CommunicationsQuotesGetResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    quote: typing.Optional[CommunicationsQuotesGetResponseQuote] = pydantic.Field(
        alias="quote", default=None
    )
