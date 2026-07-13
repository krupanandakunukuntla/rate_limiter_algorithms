import time

class SlidingWindowLog:

    """
    This algorithm overcomes the disadvatanges of fixed window counter, but it consumes memory. Sliding  Window counter adress the meory problem
    """

    def __init__(self, limit, window_size):
        self._limit = limit
        self._window_size = window_size
        self._log = []

    def allow(self):
        now = time.monotonic()
        cutoff = now - self._window_size
        self._log = list(filter(lambda t: t >= cutoff, self._log))

        if len(self._log) < self._limit:
            self._log.append(now)
            return True
        else:
            return False




if __name__ == "__main__":
    limiter = SlidingWindowLog(limit=5, window_size=1)   # same as the fixed-window test

    print("burst A:", [limiter.allow() for _ in range(7)])
    time.sleep(0.3)                                       # same 0.3s gap that fooled fixed window
    print("burst B:", [limiter.allow() for _ in range(7)])

