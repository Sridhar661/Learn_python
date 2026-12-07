import time
from typing import Callable, TypeVar

T = TypeVar("T")


def retry(
    func: Callable[[], T],
    retries: int = 3,
    delay: float = 0.5,
    exceptions: tuple[type[Exception], ...] = (Exception,),
) -> T:
  for attempt in range(1, retries + 1):
    try:
      return func()
    except exceptions:
      if attempt == retries:
        raise
      time.sleep(delay * (2 ** (attempt - 1)))
  raise RuntimeError("Unreachable")