

from asyncua.sync import Client

endpoint = "opc.tcp://LAPTOP-N66K9HR8.home:53530/OPCUA/SimulationServer"

with Client(endpoint) as client:
    objects = client.nodes.root.get_child(["0:Objects"])
    for child in objects.get_children():
        for var in child.get_children():
            print(var, var.read_browse_name(), var.nodeid)
