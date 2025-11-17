import time
from asyncua.sync import Server

def ThreadOPCServer(shared, endpoint="opc.tcp://LAPTOP-N66K9HR8.home:53530/OPCUA/SimulationServer"):
    server = Server()
    server.set_endpoint(endpoint)
    
    uri = "http://localhost/mynamespace"
    idx = server.register_namespace(uri)

    server.start()
    print(f"[ThreadOPCServer] Servidor OPC-UA iniciado en {endpoint}")

    # Crear nodo senoidal
    myobj = server.nodes.objects.add_object(idx, "SenoidalData")
    senoidal_node = myobj.add_variable(idx, "Senoidal", 0.0)
    senoidal_node.set_writable(False)

    try:
        while True:
            time.sleep(0.05)  # 50 Hz
            with shared.sem:
                seno = shared.senoidal
            senoidal_node.write_value(seno)
    finally:
        server.stop()
        print("[ThreadOPCServer] Servidor OPC-UA detenido")
