import time 


# In token vukcet allows burst, memory effiecent, lazy_refill with last_refll attribute

class TokenBucket:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self._tokens = capacity # intially bucket is full
        self.last_refill = time.monotonic()

    def _refill(self):
        now = time.monotonic()
        elapsed = now - self.last_refill
        self._tokens = self._tokens + elapsed * self.refill_rate
        self._tokens = min(self.capacity, self._tokens)
        self.last_refill = now

    def allow(self, cost=1):
        self._refill()
        if self._tokens >= cost:
            self._tokens -= cost
            return True
        else:
            return False

    @property 
    def tokens(self):
        return self._tokens



if __name__ == "__main__":
    bucket = TokenBucket(capacity=5, refill_rate=2)
    for i in range(8):
        time.sleep(1.5)
        print(i, bucket.allow(), round(bucket.tokens, 2))