import time

class SlidingWindowCounter:

    def __init__(self, limit, window_size):
        self._limit = limit
        self._window_size = window_size
        self._current_count = 0
        self._previous_count = 0
        now = time.monotonic()
        self._window_id = int(now / self._window_size)
    
    def allow(self):
        now = time.monotonic()
        current_window = int(now/self._window_size)
        if current_window == self._window_id:
            return self._is_valid_request(now)
        elif (current_window - 1) == self._window_id:
            self._previous_count = self._current_count
            self._current_count = 0
            self._window_id = current_window
            return self._is_valid_request(now)
        else:
            self._previous_count = 0
            self._current_count = 1
            self._window_id = current_window
            return True
            
    def _is_valid_request(self, current_time):
        elapsed =  current_time % self._window_size
        overlap = (self._window_size - elapsed) / self._window_size 
        estimate = self._current_count + self._previous_count * overlap
        if estimate < self._limit:
            self._current_count += 1
            return True
        else:
            return False


        
