import time

DEFAULT_DELAY = 1.0

def rate_limit(delay=DEFAULT_DELAY):
    time.sleep(delay)