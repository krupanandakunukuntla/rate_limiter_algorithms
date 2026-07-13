import time

class FixedWindowCounter:
    """
    This algorithm have fixed window and Counter. For every new window , counter will be reset
    Example: Window time is one minute and counter is 5. For each request counter will be reduced once it reaches zero remaning requests will be dropped
    But it has uncontrolled burst , If all requests came in last 5 seconds and counter will be reset. it allows 5 requests with in next 5 seconds.
    If attacker found this trait They can cause some extenet of damage.
    Donot choose this app server sensitive to burst like payment services
    """
    def __init__(self, limit, window_size):
        self._limit = limit
        self._window_size = window_size
        self._count = 0
        now = time.monotonic()
        self.window_id = int((now / self._window_size))
    
    def allow(self):
        now = time.monotonic()
        current_window_id = int((now / self._window_size))
        if current_window_id != self.window_id:
            self._count = 0
            self.window_id = current_window_id
        
        if self._count < self._limit:
            self._count += 1
            return True
        else:
            return False

if __name__ == "__main__":
    limiter = FixedWindowCounter(limit=5, window_size=1)   # 5 per second

    # 1. Aim: sleep until we're just BEFORE a window boundary.
    now = time.monotonic()
    into_window = now % limiter._window_size           # how far into current window
    time.sleep(limiter._window_size - into_window - 0.15)   # stop ~0.15s before the edge

    # 2. Burst A — fire at the TAIL END of window 1
    print("end of window 1:  ", [limiter.allow() for _ in range(7)])

    # 3. Cross the boundary into window 2
    time.sleep(0.3)

    # 4. Burst B — fire at the START of window 2
    print("start of window 2:", [limiter.allow() for _ in range(7)])

