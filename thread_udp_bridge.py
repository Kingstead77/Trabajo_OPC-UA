import threading
import json
import socket
import time

class ThreadUDPBridge(threading.Thread):
    def __init__(self, shared, period=0.01):
        super().__init__(daemon=True)
        self.shared = shared
        self.period = period
        self.dest = ("100.119.21.72", 9000)
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.running = True
        self.tx_seq = 0

    def run(self):
        while self.running:
            with self.shared.sem:
                data = {
                    "seq": self.tx_seq,
                    "sample_seq": self.shared.seq,
                    "ts_ns": self.shared.timestamp_ns,
                    "counter": self.shared.counter,
                    "random": self.shared.random
                }

            payload = json.dumps(data).encode("utf-8")
            self.sock.sendto(payload, self.dest)

            print(f"[UDP Bridge] {json.dumps(data)}")
            self.tx_seq += 1
            time.sleep(self.period)

    def stop(self):
        self.running = False
