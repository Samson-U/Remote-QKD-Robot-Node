
const API_BASE = "http://127.0.0.1:8000";

const canvas = document.getElementById("robotCanvas");
const ctx = canvas.getContext("2d");

function drawRobot(x, y, keys) {

    if (!ctx) return;

    // Clear canvas
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw background grid (light grey)
    ctx.strokeStyle = "#222";
    for (let i = 0; i < canvas.width; i += 50) {
        ctx.beginPath();
        ctx.moveTo(i, 0);
        ctx.lineTo(i, canvas.height);
        ctx.stroke();
    }
    for (let i = 0; i < canvas.height; i += 50) {
        ctx.beginPath();
        ctx.moveTo(0, i);
        ctx.lineTo(canvas.width, i);
        ctx.stroke();
    }

    // Scale coordinates strongly so movement is visible
    let scale = 40;

    let canvasX = canvas.width / 2 + (x * scale);
    let canvasY = canvas.height / 2 - (y * scale);

    // Clamp inside canvas
    canvasX = Math.max(20, Math.min(canvas.width - 20, canvasX));
    canvasY = Math.max(20, Math.min(canvas.height - 20, canvasY));

    // Draw robot circle
    ctx.fillStyle = keys < 500 ? "red" : "lime";

    ctx.beginPath();
    ctx.arc(canvasX, canvasY, 20, 0, Math.PI * 2);
    ctx.fill();

    // Add outline for visibility
    ctx.strokeStyle = "white";
    ctx.lineWidth = 2;
    ctx.stroke();

    // Add label
    ctx.fillStyle = "white";
    ctx.font = "14px Arial";
    ctx.fillText("robot_01", canvasX - 25, canvasY - 25);
}

async function fetchNodes() {
    try {
        const response = await fetch(`${API_BASE}/nodes`);

        if (!response.ok) {
            throw new Error("API error");
        }

        const data = await response.json();
        console.log("RAW DATA:", data);


        // Convert dictionary to array
        const nodes = Object.entries(data).map(([node_id, value]) => ({
            node_id,
            ...value
        }));

        renderNodes(nodes);

    } catch (error) {
        console.error("Dashboard fetch error:", error);
    }
}

function renderNodes(nodes) {
    const tbody = document.querySelector("#nodesTable tbody");
    tbody.innerHTML = "";

    nodes.forEach(node => {
    const x = node.location?.x ?? 0;
    const y = node.location?.y ?? 0;
    const keys = node.available_keys ?? 0;
    const status = node.status ?? "unknown";

    drawRobot(x, y, keys);

    const row = document.createElement("tr");
    row.innerHTML = `
        <td>${node.node_id}</td>
        <td>${x}</td>
        <td>${y}</td>
        <td class="${keys < 500 ? 'status-low' : 'status-active'}">${keys}</td>
        <td>${status}</td>
    `;
        tbody.appendChild(row);
    });
}

setInterval(fetchNodes, 3000);
fetchNodes();
