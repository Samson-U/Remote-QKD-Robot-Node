from .database import nodes

def register_node(data):
    nodes[data.node_id] = {
        "type": data.node_type,
        "location": data.location,
        "available_keys": data.key_buffer_size,
        "status": "active"
    }
    print("REGISTER CALLED:", data.node_id)
    return {"message": "Node registered"}

def update_node_status(data):
    if data.node_id in nodes:
        nodes[data.node_id]["location"] = data.location
        nodes[data.node_id]["available_keys"] = data.available_keys
        return {"message": "Status updated"}
    print("STATUS UPDATE:", data.node_id)
    return {"error": "Node not found"}


def get_all_nodes():
    return nodes
