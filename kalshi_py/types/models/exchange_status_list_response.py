import pydantic
import typing


class ExchangeStatusListResponse(pydantic.BaseModel):
    """
    ExchangeStatusListResponse
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    exchange_active: typing.Optional[bool] = pydantic.Field(
        alias="exchange_active", default=None
    )
    """
    False if the core Kalshi exchange is no longer taking any state changes at all. This includes but is not limited to trading, new users, and transfers. True unless we are under maintenance.
    """
    exchange_estimated_resume_time: typing.Optional[typing.Any] = pydantic.Field(
        alias="exchange_estimated_resume_time", default=None
    )
    trading_active: typing.Optional[bool] = pydantic.Field(
        alias="trading_active", default=None
    )
    """
    True if we are currently permitting trading on the exchange. This is true during trading hours and false outside exchange hours. Kalshi reserves the right to pause at any time in case issues are detected.
    """
