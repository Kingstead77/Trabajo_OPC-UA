import threading
import time

class SharedData:
    def __init__(self):
        self.sem = threading.Semaphore(1)  
        self.counter = 0
        self.random = 0.0
        self.senoidal = 0.0
        self.seq = 0
        self.timestamp_ns = 0

    def update(self, counter, random_v, seno):
        with self.sem:
            self.counter = counter
            self.random = random_v
            self.senoidal = seno
            self.timestamp_ns = time.time_ns()
            self.seq += 1
