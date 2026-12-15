from collections.abc import Callable
from datetime import datetime
from functools import wraps
from uuid import uuid7
from zoneinfo import ZoneInfo

from .logger import Logger

jst = ZoneInfo("Asia/Tokyo")


def _duration_since(started_at: datetime) -> dict[str, str | float]:
    elapsed = datetime.now(tz=jst) - started_at
    return {"str": str(elapsed), "TotalSeconds": elapsed.total_seconds()}


def logging_function(
    logger: Logger,
    *,
    write: bool = True,
    with_return: bool = True,
    with_args: bool = True,
):
    def decorator[**P, R](func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def process(*args: P.args, **kwargs: P.kwargs) -> R:
            function_name = process.__name__
            call_id = str(uuid7())
            started_at = datetime.now(tz=jst)
            call_data = {"FunctionName": function_name, "CallID": call_id}
            arguments = {"Args": args, "KwArgs": kwargs}
            visible_arguments = arguments if with_args else {}
            try:
                if write:
                    logger.debug(
                        f'start function "{function_name}" ({call_id})',
                        data={**call_data, **visible_arguments},
                    )

                result = func(*args, **kwargs)

                if write:
                    success_data: dict[str, object] = {
                        **call_data,
                        "Duration": _duration_since(started_at),
                        **visible_arguments,
                    }
                    if with_return:
                        success_data["Return"] = result
                    logger.debug(
                        f'succeeded function "{function_name}" ({call_id})',
                        data=success_data,
                    )

                return result
            except Exception as error:
                logger.debug(
                    f'failed function "{function_name}" ({call_id})',
                    exc_info=True,
                    data={
                        **call_data,
                        "Duration": _duration_since(started_at),
                        **arguments,
                        "Error": {"type": str(type(error)), "message": str(error)},
                    },
                )
                raise

        return process

    return decorator
