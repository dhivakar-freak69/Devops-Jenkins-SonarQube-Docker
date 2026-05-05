from flask import Flask, jsonify, request, render_template, abort
from datetime import datetime
import uuid

app = Flask(__name__)

# --- In-memory "database" ---
tasks = {}

def make_task(title, description="", priority="medium"):
    tid = str(uuid.uuid4())[:8]
    tasks[tid] = {
        "id": tid,
        "title": title,
        "description": description,
        "priority": priority,
        "completed": False,
        "created_at": datetime.utcnow().isoformat() + "Z"
    }
    return tasks[tid]

# Seed some tasks
make_task("Set up Flask project", "Initialize repo and install dependencies", "high")
make_task("Design REST API", "Define endpoints and response schemas", "high")
make_task("Write unit tests", "Cover all API endpoints with pytest", "medium")
make_task("Deploy to production", "Configure gunicorn and nginx", "low")


# ── Web UI ──────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


# ── REST API ─────────────────────────────────────────────────────────────────

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    """Return all tasks, optionally filtered by ?completed=true/false"""
    result = list(tasks.values())
    completed_filter = request.args.get("completed")
    if completed_filter is not None:
        flag = completed_filter.lower() == "true"
        result = [t for t in result if t["completed"] == flag]
    return jsonify({"tasks": result, "count": len(result)})


@app.route("/api/tasks/<task_id>", methods=["GET"])
def get_task(task_id):
    """Return a single task by ID."""
    task = tasks.get(task_id)
    if not task:
        abort(404)
    return jsonify(task)


@app.route("/api/tasks", methods=["POST"])
def create_task():
    """Create a new task. Body: {title, description?, priority?}"""
    data = request.get_json(force=True) or {}
    title = data.get("title", "").strip()
    if not title:
        return jsonify({"error": "title is required"}), 400
    task = make_task(
        title,
        description=data.get("description", ""),
        priority=data.get("priority", "medium")
    )
    return jsonify(task), 201


@app.route("/api/tasks/<task_id>", methods=["PATCH"])
def update_task(task_id):
    """Partially update a task."""
    task = tasks.get(task_id)
    if not task:
        abort(404)
    data = request.get_json(force=True) or {}
    for field in ("title", "description", "priority", "completed"):
        if field in data:
            task[field] = data[field]
    return jsonify(task)


@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Delete a task by ID."""
    task = tasks.pop(task_id, None)
    if not task:
        abort(404)
    return jsonify({"deleted": task_id})


@app.route("/api/stats", methods=["GET"])
def stats():
    """Return aggregate statistics."""
    all_tasks = list(tasks.values())
    by_priority = {}
    for t in all_tasks:
        p = t["priority"]
        by_priority[p] = by_priority.get(p, 0) + 1
    return jsonify({
        "total": len(all_tasks),
        "completed": sum(1 for t in all_tasks if t["completed"]),
        "pending": sum(1 for t in all_tasks if not t["completed"]),
        "by_priority": by_priority
    })


# ── Error handlers ────────────────────────────────────────────────────────────

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(405)
def method_not_allowed(e):
    return jsonify({"error": "Method not allowed"}), 405


if __name__ == "__main__":
    app.run(debug=True, port=5000)
