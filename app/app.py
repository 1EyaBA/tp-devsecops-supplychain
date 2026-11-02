"""TaskBoard API — petite API REST de gestion de tâches + interface web."""
from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

_tasks = [
    {"id": 1, "title": "Configurer le pipeline CI", "done": True},
    {"id": 2, "title": "Déployer sur Kubernetes", "done": False},
]


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/health")
def health():
    return jsonify(status="ok")


@app.get("/api/tasks")
def list_tasks():
    return jsonify(_tasks)


@app.post("/api/tasks")
def create_task():
    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "")).strip()
    if not title:
        return jsonify(error="title est obligatoire"), 400
    task = {"id": max((t["id"] for t in _tasks), default=0) + 1, "title": title[:120], "done": False}
    _tasks.append(task)
    return jsonify(task), 201


@app.patch("/api/tasks/<int:task_id>")
def toggle_task(task_id):
    for task in _tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            return jsonify(task)
    return jsonify(error="tâche introuvable"), 404
