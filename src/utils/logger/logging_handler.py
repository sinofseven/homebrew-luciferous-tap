import os
from collections.abc import Callable
from functools import wraps

from .logger import Logger

EXCLUDE_ENV_KEYS = {
    "AWS_ACCESS_KEY_ID",
    "AWS_LAMBDA_LOG_GROUP_NAME",
    "AWS_LAMBDA_LOG_STREAM_NAME",
    "AWS_LAMBDA_RUNTIME_API",
    "AWS_SECRET_ACCESS_KEY",
    "AWS_SESSION_TOKEN",
    "AWS_XRAY_CONTEXT_MISSING",
    "AWS_XRAY_DAEMON_ADDRESS",
    "_AWS_XRAY_DAEMON_ADDRESS",
    "_AWS_XRAY_DAEMON_PORT",
}


def logging_handler(logger: Logger, *, with_return: bool = True) -> Callable:
    def decorator(handler: Callable) -> Callable:

        # noinspection PyProtectedMember
        @wraps(handler)
        @logger._powertools_logger.inject_lambda_context()
        def process(event, context, *args, **kwargs):
            try:
                logger.debug(
                    "event and environment variables",
                    data={
                        "event": event,
                        "env": {
                            k: os.getenv(k)
                            for k in sorted(os.environ.keys())
                            if k not in EXCLUDE_ENV_KEYS
                        },
                    },
                )
            except Exception as e:
                logger.warning(
                    f"error occurred in logging event and environment variables: {e}",
                    exc_info=True,
                    data={"ErrorType": str(type(e)), "ErrorMessage": str(e)},
                )

            try:
                result = handler(event, context, *args, **kwargs)
                if with_return:
                    logger.debug("handler return", data={"Return": result})
                return result
            except Exception as e:
                error_message = str(e)
                logger.exception(
                    f"error occurred in handler: {error_message}",
                    data={"Error": {"Type": str(type(e)), "Message": error_message}},
                )
                raise

        return process

    return decorator
