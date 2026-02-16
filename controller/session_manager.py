from .database import nodes, sessions

def request_session(data):
    if data.source not in nodes:
        return {"error": "Source node not found"}

    if nodes[data.source]["available_keys"] < data.required_keys:
        return {"error": "Not enough keys"}

    nodes[data.source]["available_keys"] -= data.required_keys

    sessions[data.source] = {
        "destination": data.destination,
        "allocated_keys": data.required_keys
    }

    return {"message": "Session allocated"}

def get_all_sessions():
    return sessions
