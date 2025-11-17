# thread_reader.py
import threading
import time
from asyncua.sync import Client

class ThreadReader(threading.Thread):
    def __init__(self, endpoint, shared, period=0.02):
        super().__init__(daemon=True)
        self.endpoint = endpoint
        self.shared = shared
        self.period = period
        self.running = True

    def run(self):
        print("[ThreadReader] Iniciando conexión OPC-UA...")

        with Client(self.endpoint) as client:
            print(f"[ThreadReader] Conectado a {self.endpoint}")

            node_counter  = client.get_node("ns=3;i=1001")
            node_random   = client.get_node("ns=3;i=1002")
            node_senoidal = client.get_node("ns=3;i=1004")

            while self.running:
                v_counter = node_counter.read_value()
                v_random  = node_random.read_value()
                v_seno    = node_senoidal.read_value()

                self.shared.update(v_counter, v_random, v_seno)

                print(f"[ThreadReader] counter={v_counter}   random={v_random}   seno={v_seno}")

                time.sleep(self.period)

    def stop(self):
        self.running = False
