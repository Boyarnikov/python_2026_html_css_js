from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("03_form.html", errors={}, values={})

    values = {
        "username": request.form.get("username", "").strip(),
        "email":    request.form.get("email", "").strip(),
        "age":      request.form.get("age", "").strip(),
    }

    errors = {}

    if len(values["username"]) < 3:
        errors["username"] = "Минимум 3 символа"

    if "@" not in values["email"]:
        errors["email"] = "Некорректный email"

    if not values["age"].isdigit() or not (18 <= int(values["age"]) <= 120):
        errors["age"] = "Возраст от 18 до 120"

    if errors:
        # Возвращаем форму с ошибками и сохраняем введённые значения
        return render_template("03_form.html", errors=errors, values=values)

    # POST/Redirect/GET: редирект предотвращает повторную отправку при F5
    return redirect(url_for("success", name=values["username"]))


@app.route("/success/<name>")
def success(name):
    return f"<h2>Добро пожаловать, {name}!</h2><a href='/'>Назад</a>"


if __name__ == "__main__":
    app.run(debug=True)
