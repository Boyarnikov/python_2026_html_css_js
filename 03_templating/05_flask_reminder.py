from flask import Flask, request

app = Flask(__name__)

# Маршрут связывает URL с функцией
@app.route("/")
def index():
    return "Главная страница"

# Параметры из URL передаются как аргументы функции
@app.route("/hello/<name>")
def hello(name):
    return f"Привет, {name}!"

# methods указывает какие HTTP-методы принимает маршрут
@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        # данные формы доступны через request.form
        return f"Получено: {dict(request.form)}"
    return "Отправьте POST-запрос"


if __name__ == "__main__":
    # debug=True — автоперезагрузка при изменении кода
    app.run(debug=True)
