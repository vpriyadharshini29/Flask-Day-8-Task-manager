from flask import Flask, render_template, jsonify, request
from uuid import uuid4

app = Flask(__name__)

# In-memory storage
TASKS = [
    {"id": str(uuid4()), "title": "Buy groceries", "done": False},
    {"id": str(uuid4()), "title": "Finish Flask app", "done": True},
]

@app.route('/')
def index():
    return render_template('index.html', title='Task Manager', tasks=TASKS)

@app.get('/api/tasks')
def get_tasks():
    return jsonify(TASKS)

@app.post('/api/tasks')
def add_task():
    data = request.get_json(force=True)
    title = (data or {}).get('title', '').strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400
    task = {"id": str(uuid4()), "title": title, "done": False}
    TASKS.append(task)
    return jsonify(task), 201

@app.delete('/api/tasks/<task_id>')
def delete_task(task_id):
    global TASKS
    before = len(TASKS)
    TASKS = [t for t in TASKS if t["id"] != task_id]
    if len(TASKS) == before:
        return jsonify({"error": "Not found"}), 404
    return jsonify({"ok": True})

if __name__ == '__main__':
    app.run(debug=True)
