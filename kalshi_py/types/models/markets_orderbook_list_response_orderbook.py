import pydantic
import typing


class MarketsOrderbookListResponseOrderbook(pydantic.BaseModel):
    """
    MarketsOrderbookListResponseOrderbook
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    no: typing.Optional[typing.List[typing.List[int]]] = pydantic.Field(
        alias="no", default=None
    )
    """
    Array of price levels for no orders. Each level is [price, quantity] where price is in cents or centicents based on use_centi_cent parameter.
    """
    no_dollars: typing.Optional[typing.Any] = pydantic.Field(
        alias="no_dollars", default=None
    )
    """
    Array of price levels representing no orders. Each level is [dollars, contract_count].
    """
    yes: typing.Optional[typing.List[typing.List[int]]] = pydantic.Field(
        alias="yes", default=None
    )
    """
    Array of price levels for yes orders. Each level is [price, quantity] where price is in cents or centicents based on use_centi_cent parameter.
    """
    yes_dollars: typing.Optional[typing.Any] = pydantic.Field(
        alias="yes_dollars", default=None
    )
    """
    Array of price levels representing yes orders. Each level is [dollars, contract_count].
    """
