from jinja2 import Environment, FileSystemLoader
import os

# FileSystemLoader загружает шаблоны из папки на диске
templates_dir = os.path.join(os.path.dirname(__file__), "templates")
env = Environment(loader=FileSystemLoader(templates_dir))

# child.html расширяет base.html и подставляет значения в блоки
template = env.get_template("child.html")
result = template.render(title="Моя страница", content="Добро пожаловать на сайт!")
print(result)
