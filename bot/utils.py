import time

from bot.config import MAX_RETRIES


def retry_operation(func):

    def wrapper(*args, **kwargs):

        last_exception = None

        for attempt in range(MAX_RETRIES):

            try:
                return func(*args, **kwargs)

            except Exception as e:

                last_exception = e

                print(
                    f"Retry {attempt + 1}/{MAX_RETRIES}..."
                )

                time.sleep(1)

        raise last_exception

    return wrapper