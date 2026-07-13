import time 

class LeakyBucket:
    def __init__(self, capacity, leak_rate):
        self._capacity = capacity
        self._leak_rate = leak_rate
        self._last_leak = time.monotonic()
        self._level = 0.
    
    @property
    def level(self):
        return self._level

    def _leak(self):
        now = time.monotonic()
        self._level = self._level - (now - self._last_leak) * self._leak_rate
        self._level = max(0.0, self._level)
        self._last_leak = now
    
    def allow(self, cost=1):
        self._leak()
        if (self._level + cost) > self._capacity:
            return False
        else:
            self._level += cost
            return True


if __name__ == "__main__":
    bucket = LeakyBucket(capacity=3, leak_rate=1)
    for i in range(6):
      print(i, bucket.allow(), round(bucket.level, 2))
      time.sleep(0.5)
