from token_bucket import TokenBucket
class RateLimiter:
    def __init__(self, capacity, refill_rate):
        self.__capacity = capacity
        self.__refill_rate = refill_rate
        self.__bucket = {}
    
    def allow(self, identity, cost=1):
        if identity not in self.__bucket:
            self.__bucket[identity] = TokenBucket(self.__capacity, self.__refill_rate)
        return self.__bucket[identity].allow(cost)
    

limiter = RateLimiter(capacity=2, refill_rate=1)
print("alice:", limiter.allow("alice"))   # True
print("alice:", limiter.allow("alice"))   # True
print("alice:", limiter.allow("alice"))   # False — alice's bucket empty
print("bob:  ", limiter.allow("bob"))     # True — bob has his OWN bucket!
