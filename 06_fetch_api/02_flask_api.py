from flask import Flask, jsonify, request

app = Flask(__name__)

# Простые данные в памяти вместо базы данных
tasks = [
    {"id": 1, "title": "Изучить HTML", "done": True},
    {"id": 2, "title": "Изучить CSS",  "done": False},
    {"id": 3, "title": "Изучить JS",   "done": False},
]


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


@app.route("/api/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = next((t for t in tasks if t["id"] == task_id), None)
    if task is None:
        # Всегда возвращай JSON-ошибку из JSON API, а не HTML
        return jsonify({"error": "Задача не найдена"}), 404
    return jsonify(task)


@app.route("/api/tasks", methods=["POST"])
def create_task():
    # Данные приходят как JSON в теле запроса (не request.form)
    data = request.get_json()
    if not data or not data.get("title", "").strip():
        return jsonify({"error": "Поле title обязательно"}), 400

    new_task = {
        "id":    max(t["id"] for t in tasks) + 1,
        "title": data["title"].strip(),
        "done":  False,
    }
    tasks.append(new_task)
    return jsonify(new_task), 201  # 201 Created


@app.route("/api/tasks/<int:task_id>", methods=["PATCH"])
def update_task(task_id):
    task = next((t for t in tasks if t["id"] == task_id), None)
    if task is None:
        return jsonify({"error": "Задача не найдена"}), 404

    data = request.get_json() or {}
    if "done" in data:
        task["done"] = bool(data["done"])
    if "title" in data and data["title"].strip():
        task["title"] = data["title"].strip()

    return jsonify(task)


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    task = next((t for t in tasks if t["id"] == task_id), None)
    if task is None:
        return jsonify({"error": "Задача не найдена"}), 404

    tasks = [t for t in tasks if t["id"] != task_id]
    return "", 204  # 204 No Content — успех без тела ответа


if __name__ == "__main__":
    app.run(debug=True)
