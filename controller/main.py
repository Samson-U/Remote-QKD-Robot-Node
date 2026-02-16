from fastapi import FastAPI
from .models import RegisterNode, NodeStatus, SessionRequest
from .node_registry import register_node, update_node_status, get_all_nodes
from .session_manager import request_session, get_all_sessions
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from fastapi.middleware.cors import CORSMiddleware




BASE_DIR = os.path.dirname(__file__)
static_path = os.path.join(BASE_DIR, "static")


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=static_path), name="static")

@app.get("/")
def serve_dashboard():
    return FileResponse(os.path.join(static_path, "index.html"))


@app.post("/register_node")
def register(data: RegisterNode):
    return register_node(data)


@app.post("/node_status")
def status(data: NodeStatus):
    return update_node_status(data)


@app.post("/request_session")
def session(data: SessionRequest):
    return request_session(data)


@app.get("/nodes")
def nodes():
    return get_all_nodes()


@app.get("/sessions")
def sessions():
    return get_all_sessions()
