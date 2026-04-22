from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/register", methods=["GET", "POST"])
def register():
    errors = {}
    values = {}

    if request.method == "POST":
        values["username"] = request.form.get("username", "").strip()
        values["email"] = request.form.get("email", "").strip()

        if not values["username"]:
            errors["username"] = "Имя не может быть пустым"
        if "@" not in values["email"]:
            errors["email"] = "Некорректный email"

        if not errors:
            return f"Зарегистрирован: {values['username']}"

    # При ошибках передаём обратно values чтобы не сбрасывать поля формы
    return render_template("07_form.html", errors=errors, values=values)


if __name__ == "__main__":
    app.run(debug=True)
