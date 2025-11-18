import threading
import time
from shared_data import SharedData
from thread_reader import ThreadReader
from thread_udp_bridge import ThreadUDPBridge
from thread_opc_server import ThreadOPCServer

if __name__ == "__main__":
    shared = SharedData()

    # Thread1: cliente OPC-UA Prosys
    reader = ThreadReader("opc.tcp://localhost:53530/OPCUA/SimulationServer", shared)
    reader.start()

    # Thread3: UDP bridge
    # hay que modificar donde se envía al ignition ahora está para imprimirse en terminal
    #udp = ThreadUDPBridge(shared, ("100.93.177.37", 9000))
    udp = ThreadUDPBridge(shared, period= 0.05)
    udp.start()

    # Thread2: servidor OPC-UA propio
    #opc_server_thread = threading.Thread(target=ThreadOPCServer, args=(shared,), daemon=True)
    #opc_server_thread.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        reader.stop()
        udp.stop()
        print("Aplicación finalizada")
