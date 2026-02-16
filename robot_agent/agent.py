import requests
import yaml
from .mobility import Mobility
from .qkd_interface import QKDInterface
from .utils import wait
import os

BASE_DIR = os.path.dirname(__file__)
config_path = os.path.join(BASE_DIR, "config.yaml")

with open(config_path) as f:
    config = yaml.safe_load(f)

CONTROLLER = config["controller_url"]
NODE_ID = config["node_id"]
KEY_THRESHOLD = config["key_threshold"]

mobility = Mobility()
qkd = QKDInterface()

def register():
    data = {
        "node_id": NODE_ID,
        "node_type": "mobile_qkd_node",
        "location": {"x": 0, "y": 0},
        "key_buffer_size": qkd.get_key_count()
    }
    requests.post(f"{CONTROLLER}/register_node", json=data)

def send_status():
    location = mobility.update_position()
    keys = qkd.consume_keys()

    data = {
        "node_id": NODE_ID,
        "location": location,
        "available_keys": keys
    }

    requests.post(f"{CONTROLLER}/node_status", json=data)

def request_session():
    data = {
        "source": NODE_ID,
        "destination": "fixed_node_A",
        "required_keys": 500
    }

    response = requests.post(f"{CONTROLLER}/request_session", json=data)
    print(response.json())

# Start
register()

while True:
    send_status()

    if qkd.get_key_count() < KEY_THRESHOLD:
        request_session()

    wait(5)