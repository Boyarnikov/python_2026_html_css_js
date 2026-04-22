from flask import Flask, render_template, jsonify, request
import threading, time

app = Flask(__name__)

job    = {"step": 0, "message": "", "done": False}
_event = threading.Event()

STEPS = [
    "Загрузка данных...",
    "Обработка записей...",
    "Формирование отчёта...",
    "Готово!",
]


def run_job():
    for i, msg in enumerate(STEPS):
        time.sleep(3)
        job["step"]    = i + 1
        job["message"] = msg
        job["done"]    = i == len(STEPS) - 1
        _event.set()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/start", methods=["POST"])
def start():
    global job
    job = {"step": 0, "message": "Запуск...", "done": False}
    _event.clear()
    threading.Thread(target=run_job, daemon=True).start()
    return "", 204


@app.route("/api/poll")
def poll():
    # Ждём пока step изменится относительно того что клиент уже видел
    last_step = int(request.args.get("step", 0))
    deadline  = time.time() + 20

    while time.time() < deadline:
        if job["step"] > last_step:
            return jsonify(job)
        _event.wait(timeout=1)
        _event.clear()

    return jsonify(job)


if __name__ == "__main__":
    app.run(debug=True, threaded=True)
