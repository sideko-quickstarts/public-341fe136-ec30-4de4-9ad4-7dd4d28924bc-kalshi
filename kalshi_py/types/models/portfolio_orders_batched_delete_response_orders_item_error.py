import pydantic
import typing


class PortfolioOrdersBatchedDeleteResponseOrdersItemError(pydantic.BaseModel):
    """
    PortfolioOrdersBatchedDeleteResponseOrdersItemError
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    code: typing.Optional[str] = pydantic.Field(alias="code", default=None)
    """
    A short identifier for the error type.
    """
    details: typing.Optional[str] = pydantic.Field(alias="details", default=None)
    """
    Additional details about the error, if available.
    """
    message: typing.Optional[str] = pydantic.Field(alias="message", default=None)
    """
    A human-readable description of the error.
    """
    service: typing.Optional[str] = pydantic.Field(alias="service", default=None)
    """
    The name of the service that generated the error.
    """
