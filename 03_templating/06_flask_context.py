from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    user = {"name": "Иван", "role": "Разработчик"}
    skills = ["Python", "Flask", "Jinja2"]
    # render_template ищет файл в папке templates/ и передаёт переменные в шаблон
    return render_template("06_index.html", user=user, skills=skills)


if __name__ == "__main__":
    app.run(debug=True)
