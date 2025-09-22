import pydantic
import typing


class EventsCandlesticksListResponseMarketCandlesticksItemItemPrice(pydantic.BaseModel):
    """
    EventsCandlesticksListResponseMarketCandlesticksItemItemPrice
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    close: typing.Optional[int] = pydantic.Field(alias="close", default=None)
    close_dollars: typing.Optional[str] = pydantic.Field(
        alias="close_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    high: typing.Optional[int] = pydantic.Field(alias="high", default=None)
    high_dollars: typing.Optional[str] = pydantic.Field(
        alias="high_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    low: typing.Optional[int] = pydantic.Field(alias="low", default=None)
    low_dollars: typing.Optional[str] = pydantic.Field(
        alias="low_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    mean: typing.Optional[int] = pydantic.Field(alias="mean", default=None)
    mean_dollars: typing.Optional[str] = pydantic.Field(
        alias="mean_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    open: typing.Optional[int] = pydantic.Field(alias="open", default=None)
    open_dollars: typing.Optional[str] = pydantic.Field(
        alias="open_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
    previous: typing.Optional[int] = pydantic.Field(alias="previous", default=None)
    previous_dollars: typing.Optional[str] = pydantic.Field(
        alias="previous_dollars", default=None
    )
    """
    Fixed point representation of a subpenny dollar amount e.g. 1.2345 indicates $1.23 and 45/100 of a cent.
    """
